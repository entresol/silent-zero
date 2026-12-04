/*
 * SPDX-License-Identifier: BSD-2-Clause
 *
 * The control loop: once a period it decides what the plant receives, and it has the last word. It passes the
 * agent's setpoint on only while a valid lease covers it and the envelope allows it; otherwise it sends the safe
 * command. It checks expiry against its own clock, so a broker that is slow, stopped or wrong cannot extend the
 * agent's authority in time, and the envelope check does not trust the broker's lease at all.
 *
 * The loop drives the goldfish RTC itself: an absolute alarm at the end of every period, re-armed against a fixed
 * schedule so that periods do not drift. Register layout: Android emulator, "goldfish-rtc" in
 * GOLDFISH-VIRTUAL-HARDWARE.TXT; QEMU hw/rtc/goldfish_rtc.c.
 */
#include <stdbool.h>
#include <stdint.h>
#include <microkit.h>
#include "log.h"
#include "slice.h"

#define RTC_IRQ 0
#define PLANT 1

#define RTC_TIME_LOW 0
#define RTC_TIME_HIGH 1
#define RTC_ALARM_LOW 2
#define RTC_ALARM_HIGH 3
#define RTC_IRQ_ENABLED 4
#define RTC_CLEAR_INTERRUPT 7

uintptr_t rtc_base;
uintptr_t lease_slot;
uintptr_t command_slot;
uintptr_t actuation_slot;
uintptr_t state_slot;

static volatile uint32_t *rtc;
static uint64_t deadline; /* RTC time at which the current period ends */
static uint64_t period;
static uint64_t command_seq;               /* sequence number of the newest command seen */
static uint64_t command_age = STALE_PERIODS; /* periods since it changed */
static struct actuation last;                /* the actuation sent in the previous period */

static uint64_t rtc_now(void)
{
    uint64_t low = rtc[RTC_TIME_LOW]; /* reading the low half latches the high half */

    return low | (uint64_t)rtc[RTC_TIME_HIGH] << 32;
}

static void rtc_arm(uint64_t at)
{
    rtc[RTC_ALARM_HIGH] = at >> 32;
    rtc[RTC_ALARM_LOW] = (uint32_t)at; /* writing the low half sets the alarm */
}

/*
 * May the setpoint pass, given the lease the broker published and the plant's position? The plant may not yet have
 * reported acting on the previous actuation, so a step is measured from both positions it can be in.
 */
static bool permitted(const struct lease *l, const struct command *c, int64_t position, uint64_t now)
{
    uint64_t step = distance(c->setpoint, position);

    if (last.kind == MOVE && distance(c->setpoint, last.setpoint) > step)
        step = distance(c->setpoint, last.setpoint);

    if (l->id == 0 || c->lease != l->id || l->joint != JOINT)
        return false;
    if (now >= l->end)
        return false;
    if (c->setpoint < l->min || c->setpoint > l->max || step > l->vmax)
        return false;
    if (c->setpoint < ENV_MIN || c->setpoint > ENV_MAX || step > ENV_VMAX)
        return false;
    return true;
}

static void decide(uint64_t late)
{
    struct lease l;
    struct command c;
    struct state s;
    /* The decision time comes first: a lease revoked after it was still valid when the loop decided. */
    struct actuation a = { .period = period, .kind = HOLD, .decided = rdtime(), .late = late };
    uint64_t seq;
    bool have_lease = slot_read((volatile uint64_t *)lease_slot, &l, SLOT_WORDS(l), &seq);
    bool have_state = slot_read((volatile uint64_t *)state_slot, &s, SLOT_WORDS(s), &seq);
    bool have_command = slot_read((volatile uint64_t *)command_slot, &c, SLOT_WORDS(c), &seq);

    if (have_command && seq != command_seq) {
        command_seq = seq;
        command_age = 0;
    } else if (command_age < STALE_PERIODS) {
        command_age++;
    }
    bool fresh = have_command && command_age < STALE_PERIODS;

    if (have_lease && have_state && fresh && permitted(&l, &c, s.position, a.decided)) {
        a.kind = MOVE;
        a.setpoint = c.setpoint;
        a.lease = c.lease;
    }
    slot_write((volatile uint64_t *)actuation_slot, &a, SLOT_WORDS(a));
    microkit_notify(PLANT);
    last = a;
}

void init(void)
{
    rtc = (volatile uint32_t *)rtc_base;
    rtc[RTC_IRQ_ENABLED] = 1;
    deadline = rtc_now() + PERIOD_NS;
    rtc_arm(deadline);
    microkit_dbg_puts("CONTROL|INFO: running");
    log_kv("period_ns", PERIOD_NS);
    microkit_dbg_puts("\n");
}

void notified(microkit_channel ch)
{
    if (ch != RTC_IRQ)
        return;
    rtc[RTC_CLEAR_INTERRUPT] = 1;
    microkit_irq_ack(ch);

    uint64_t ended = deadline;
    deadline += PERIOD_NS;
    rtc_arm(deadline);
    period++;
    decide(rtc_now() - ended);
}
