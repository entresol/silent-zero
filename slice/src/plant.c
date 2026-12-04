/*
 * SPDX-License-Identifier: BSD-2-Clause
 *
 * The plant: one simulated joint with an ideal servo. MOVE puts it at the setpoint within the period, HOLD keeps it
 * where it is. It reports its state to the loop and records every actuation it receives, with its own position
 * before it acted, so the harness can check the invariant against what the plant actually saw.
 */
#include <stdint.h>
#include <microkit.h>
#include "slice.h"

#define CONTROL 0

uintptr_t actuation_slot;
uintptr_t state_slot;
uintptr_t trace_base;

static int64_t position;
static uint64_t last_seq; /* the actuation last acted on */

static void report(int64_t velocity)
{
    struct state s = { .position = position, .velocity = velocity };

    slot_write((volatile uint64_t *)state_slot, &s, SLOT_WORDS(s));
}

void init(void)
{
    report(0);
}

void notified(microkit_channel ch)
{
    struct trace *trace = (struct trace *)trace_base;
    struct actuation a;
    uint64_t seq;

    /*
     * A torn read leaves a gap in the trace's periods, which the harness reports. When the loop runs twice before the
     * plant does, the plant sees only the second actuation, and may be notified for it twice: it acts on each once.
     */
    if (ch != CONTROL || !slot_read((volatile uint64_t *)actuation_slot, &a, SLOT_WORDS(a), &seq) || seq == last_seq)
        return;
    last_seq = seq;

    struct trace_entry *e = &trace->entries[trace->header.count % TRACE_CAPACITY];
    e->actuation = a;
    e->received = rdtime();
    e->before = position;
    __atomic_thread_fence(__ATOMIC_SEQ_CST);
    trace->header.count++;

    if (a.kind == MOVE)
        position = a.setpoint;
    report(position - e->before);
}
