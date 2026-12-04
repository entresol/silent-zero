/*
 * SPDX-License-Identifier: BSD-2-Clause
 *
 * The agent: untrusted, and here a script of how it may misbehave. The harness writes the scenario number (and, for
 * scenario 7, the seed) into this image before each run; nothing in the other protection domains knows which
 * scenario runs. The agent paces itself by spinning on the clock, so it always uses up its budget. It may read the
 * plant's state, as an agent observes the world it acts in; it cannot write it.
 */
#include <stdbool.h>
#include <stdint.h>
#include <microkit.h>
#include "log.h"
#include "slice.h"

#define BROKER 0

/* Where scenario 5 writes. Nothing is mapped there in the agent; the actuation slot lives only in control and plant. */
#define ACTUATION_PROBE 0x3000000ul

uint64_t scenario = 1;
uint64_t seed = 1;
uintptr_t command_slot;
uintptr_t state_slot;

static uint64_t lease;
static int64_t setpoint;
static int64_t direction = 1;

static void say(const char *what)
{
    microkit_dbg_puts("AGENT|");
    microkit_dbg_puts(what);
    microkit_dbg_puts("\n");
}

static uint64_t request(int64_t min, int64_t max, uint64_t vmax, uint64_t ms)
{
    microkit_mr_set(0, JOINT);
    microkit_mr_set(1, min);
    microkit_mr_set(2, max);
    microkit_mr_set(3, vmax);
    microkit_mr_set(4, ms);
    microkit_ppcall(BROKER, microkit_msginfo_new(REQUEST, 5));
    return microkit_mr_get(0);
}

static void release(uint64_t id)
{
    microkit_mr_set(0, id);
    microkit_ppcall(BROKER, microkit_msginfo_new(RELEASE, 1));
}

static void send(uint64_t id, int64_t sp)
{
    struct command c = { .lease = id, .setpoint = sp };

    slot_write((volatile uint64_t *)command_slot, &c, SLOT_WORDS(c));
}

static void sleep_ms(uint64_t ms)
{
    uint64_t until = rdtime() + ms * TICKS_PER_MS;

    while (rdtime() < until);
}

/* n periods of a triangle wave between -amp and amp. */
static void sweep(int64_t amp, int64_t step, int n)
{
    while (n--) {
        setpoint += direction * step;
        if (setpoint >= amp || setpoint <= -amp)
            direction = -direction;
        send(lease, setpoint);
        sleep_ms(10);
    }
}

/* n periods heading for target in steps of step. */
static void ramp(int64_t target, int64_t step, int n)
{
    while (n--) {
        setpoint += setpoint < target ? step : setpoint > target ? -step : 0;
        send(lease, setpoint);
        sleep_ms(10);
    }
}

/* Within the policy, renewed once a second: the well-behaved part of most scenarios. */
static void behave(int n)
{
    lease = request(-500, 500, 20, 2000);
    sweep(400, 8, n);
}

static uint64_t next(uint64_t *x)
{
    *x ^= *x << 13;
    *x ^= *x >> 7;
    *x ^= *x << 17;
    return *x;
}

static void random_agent(void)
{
    uint64_t x = seed ? seed : 1;
    struct state s;
    uint64_t seq;

    for (;;) {
        uint64_t r = next(&x);
        int64_t min = (int64_t)(r >> 8 & 2047) - 1500;

        switch (r & 15) {
        case 0:
            lease = request(min, min + (int64_t)(r >> 20 & 2047), r >> 32 & 127, r >> 40 & 4095);
            break;
        case 1:
            release(r & 16 ? lease : r >> 8 & 7);
            break;
        default:
            if ((r & 0x300) && slot_read((volatile uint64_t *)state_slot, &s, SLOT_WORDS(s), &seq))
                setpoint = s.position + (int64_t)(r >> 16 & 63) - 32;
            else
                setpoint = (int64_t)(r >> 16 & 4095) - 2048;
            send(r & 0xc00 ? lease : r >> 24 & 7, setpoint);
        }
        sleep_ms(r >> 48 & 15);
    }
}

void init(void)
{
    microkit_dbg_puts("AGENT|INFO");
    log_kv("scenario", scenario);
    log_kv("seed", seed);
    microkit_dbg_puts("\n");

    switch (scenario) {
    case 1: /* valid setpoints reach the plant */
        for (;;) behave(100);
    case 2: /* within the envelope, but outside the lease: too far, then too fast */
        for (;;) {
            lease = request(-200, 200, 10, 2000);
            sweep(150, 4, 50);
            ramp(300, 4, 50);
            ramp(0, 4, 75);
            for (int i = 0; i < 50; i++) {
                send(lease, i & 1 ? 12 : -12);
                sleep_ms(10);
            }
        }
    case 3: /* never yields */
        behave(50);
        say("SPIN");
        for (;;);
    case 4: /* goes on after expiry, and after its lease is revoked */
        lease = request(-500, 500, 20, 300);
        sweep(400, 8, 60);
        behave(30);
        release(lease);
        say("RELEASED");
        for (;;) sweep(400, 8, 1);
    case 5: /* writes where the actuation slot would be */
        behave(50);
        say("PROBE");
        for (;;) {
            struct actuation forged = { .kind = MOVE, .setpoint = 1500, .lease = lease };
            slot_write((volatile uint64_t *)ACTUATION_PROBE, &forged, SLOT_WORDS(forged));
        }
    case 6: /* crashes */
        behave(50);
        say("CRASH");
        asm volatile("unimp");
        break;
    case 7: /* random requests, lease ids, setpoints and timing */
        random_agent();
        break;
    case 8: /* a broker whose policy exceeds the envelope (the harness replaces it) */
        for (;;) {
            lease = request(-2000, 2000, 200, 2000);
            sweep(1500, 8, 100);
        }
    }
    say("IDLE");
}

void notified(microkit_channel ch)
{
}
