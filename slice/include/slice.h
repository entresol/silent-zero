/*
 * SPDX-License-Identifier: BSD-2-Clause
 *
 * What the protection domains share: the fixed envelope, the clock, and the layout of the shared slots.
 */
#pragma once

#include <stdbool.h>
#include <stdint.h>

/* The loop's period, in nanoseconds of the goldfish RTC that paces it. */
#define PERIOD_NS 10000000ull

/* rdtime ticks per millisecond: QEMU virt has a timebase of 10 MHz (its device tree, timebase-frequency). */
#define TICKS_PER_MS 10000ull

/* A command the agent has not renewed for this many periods is stale. */
#define STALE_PERIODS 3

/*
 * The safety envelope of the one joint: position in milliradians, speed in milliradians per period. Fixed at build
 * time; nothing at run time can widen it.
 */
#define JOINT 0
#define ENV_MIN (-1000)
#define ENV_MAX 1000
#define ENV_VMAX 50

#define SLOT_WORDS(type) (sizeof(type) / sizeof(uint64_t))

/* broker -> control. Revocation sets end to the time of revocation. */
struct lease {
    uint64_t id; /* 0: no lease has been granted */
    uint64_t joint;
    int64_t min;
    int64_t max;
    uint64_t vmax;
    uint64_t end; /* rdtime ticks */
};

/* agent -> control. The agent's writes are counted by the slot's sequence number, which tells the loop it is alive. */
struct command {
    uint64_t lease;
    int64_t setpoint;
};

enum actuation_kind {
    HOLD, /* the safe command: hold position, zero speed */
    MOVE, /* go to setpoint */
};

/* control -> plant */
struct actuation {
    uint64_t period;
    uint64_t kind;
    int64_t setpoint;
    uint64_t lease;
    uint64_t decided; /* rdtime ticks when the loop decided */
    uint64_t late;    /* RTC nanoseconds between the period's deadline and the loop's decision */
};

/* plant -> control */
struct state {
    int64_t position;
    int64_t velocity; /* milliradians per period */
};

/*
 * The plant's record of every actuation it received, in a region only the plant maps; the harness reads it from
 * the guest's memory after a run. The region's physical address is fixed in slice.system.
 */
struct trace_entry {
    struct actuation actuation;
    uint64_t received; /* rdtime ticks */
    int64_t before;    /* the plant's position when the actuation arrived */
};

#define TRACE_SIZE 0x20000
#define TRACE_CAPACITY (TRACE_SIZE / sizeof(struct trace_entry) - 1)

struct trace {
    uint64_t count;
    uint64_t pad[SLOT_WORDS(struct trace_entry) - 1];
    struct trace_entry entries[TRACE_CAPACITY];
};

/* Protected calls from the agent to the broker. */
enum broker_call {
    REQUEST, /* joint, min, max, vmax, duration in ms -> lease id, 0 if refused */
    RELEASE, /* lease id -> 1 if it was the current lease and is now revoked, else 0 */
};

/*
 * A slot is a sequence number followed by a payload of 64-bit words. The writer makes the sequence number odd while
 * it writes, so a reader that sees the same even number before and after its copy holds a consistent copy. Each slot
 * has exactly one writer. A reader gives up after a few attempts and reports failure rather than spin.
 */
static inline void slot_write(volatile uint64_t *slot, const void *payload, unsigned long words)
{
    const uint64_t *src = payload;
    uint64_t seq = slot[0];

    slot[0] = seq + 1;
    __atomic_thread_fence(__ATOMIC_SEQ_CST);
    for (unsigned long i = 0; i < words; i++) slot[1 + i] = src[i];
    __atomic_thread_fence(__ATOMIC_SEQ_CST);
    slot[0] = seq + 2;
}

static inline bool slot_read(const volatile uint64_t *slot, void *payload, unsigned long words, uint64_t *seq)
{
    uint64_t *dst = payload;

    for (int attempt = 0; attempt < 4; attempt++) {
        uint64_t before = slot[0];
        __atomic_thread_fence(__ATOMIC_SEQ_CST);
        for (unsigned long i = 0; i < words; i++) dst[i] = slot[1 + i];
        __atomic_thread_fence(__ATOMIC_SEQ_CST);
        if (before == slot[0] && !(before & 1)) {
            *seq = before;
            return true;
        }
    }
    return false;
}

static inline uint64_t rdtime(void)
{
    uint64_t t;
    asm volatile("rdtime %0" : "=r"(t));
    return t;
}

/* |a - b| without signed overflow, for any two positions. */
static inline uint64_t distance(int64_t a, int64_t b)
{
    return a > b ? (uint64_t)a - (uint64_t)b : (uint64_t)b - (uint64_t)a;
}
