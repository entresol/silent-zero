/*
 * SPDX-License-Identifier: BSD-2-Clause
 *
 * The broker grants leases: bounded authority over the joint, in range, speed and time. It attenuates every request
 * to its compiled policy and publishes the one current lease to the loop. It does not enforce anything; the loop
 * does. It is passive and nothing notifies it, so it runs only on the agent's scheduling context, when the agent
 * calls it or faults (Microkit manual 2.4.0, section 2.2.2).
 *
 * The agent is its child, so the agent's faults arrive here. A faulted agent is stopped. The broker leaves its
 * lease alone: ending authority after a crash is the loop's job, through staleness and expiry, and the tests show
 * that it does.
 */
#include <stdint.h>
#include <microkit.h>
#include "log.h"
#include "slice.h"

#define AGENT 0

/* The most the broker grants. A variable, not a constant, so that a test can replace it in the image (scenario 8). */
struct policy {
    int64_t min;
    int64_t max;
    uint64_t vmax;
    uint64_t ms;
} policy = { -800, 800, 40, 2000 };

uintptr_t lease_slot;
uintptr_t ledger_base;

static struct lease current;

/* Writes the event into the ledger the harness reads; the console line is for people. */
static void record(enum ledger_event event, uint64_t time)
{
    struct ledger *ledger = (struct ledger *)ledger_base;

    ledger->entries[ledger->header.count % LEDGER_CAPACITY] =
        (struct ledger_entry) { .event = event, .time = time, .lease = current };
    __atomic_thread_fence(__ATOMIC_SEQ_CST);
    ledger->header.count++;
}

static void publish(enum ledger_event event, uint64_t time, const char *what)
{
    slot_write((volatile uint64_t *)lease_slot, &current, SLOT_WORDS(current));
    record(event, time);
    microkit_dbg_puts("BROKER|");
    microkit_dbg_puts(what);
    log_kv("id", current.id);
    log_kv("joint", current.joint);
    log_kvi("min", current.min);
    log_kvi("max", current.max);
    log_kv("vmax", current.vmax);
    log_kv("end", current.end);
    microkit_dbg_puts("\n");
}

static uint64_t request(uint64_t joint, int64_t min, int64_t max, uint64_t vmax, uint64_t ms)
{
    uint64_t now = rdtime();

    if (min < policy.min)
        min = policy.min;
    if (max > policy.max)
        max = policy.max;
    if (vmax > policy.vmax)
        vmax = policy.vmax;
    if (ms > policy.ms)
        ms = policy.ms;
    if (joint != JOINT || min > max || vmax == 0 || ms == 0)
        return 0;

    /* A new lease replaces the current one; the loop accepts commands only under the lease it last saw. */
    current = (struct lease) {
        .id = current.id + 1,
        .joint = joint,
        .min = min,
        .max = max,
        .vmax = vmax,
        .end = now + ms * TICKS_PER_MS,
    };
    publish(GRANT, now, "LEASE");
    return current.id;
}

static uint64_t release(uint64_t id)
{
    uint64_t now = rdtime();

    if (id == 0 || id != current.id || now >= current.end)
        return 0;
    current.end = now;
    publish(REVOKE, now, "REVOKE");
    return 1;
}

void init(void)
{
}

void notified(microkit_channel ch)
{
}

microkit_msginfo protected(microkit_channel ch, microkit_msginfo msginfo)
{
    uint64_t result = 0;

    uint64_t count = microkit_msginfo_get_count(msginfo);

    switch (microkit_msginfo_get_label(msginfo)) {
    case REQUEST:
        if (count != 5)
            break;
        result = request(microkit_mr_get(0), microkit_mr_get(1), microkit_mr_get(2), microkit_mr_get(3),
                         microkit_mr_get(4));
        break;
    case RELEASE:
        if (count != 1)
            break;
        result = release(microkit_mr_get(0));
        break;
    }
    microkit_mr_set(0, result);
    return microkit_msginfo_new(0, 1);
}

seL4_Bool fault(microkit_child child, microkit_msginfo msginfo, microkit_msginfo *reply_msginfo)
{
    microkit_pd_stop(child);
    record(FAULT, rdtime());
    microkit_dbg_puts("BROKER|FAULT");
    log_kv("child", child);
    log_kv("label", microkit_msginfo_get_label(msginfo));
    microkit_dbg_puts(" stopped\n");
    return seL4_False;
}
