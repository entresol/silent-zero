# The first slice: a lease at the loop

The paper's central claim in its smallest form. An untrusted agent may propose any motion. A small deterministic loop has the last word, and the agent's authority is limited in content and in time.

**Invariant.** In every period, the command the loop sends to the plant is either the safe command, or a setpoint that lies inside the fixed safety envelope and inside a lease that is valid in that period. When no valid lease exists in a period, the loop sends the safe command. This holds whatever the agent does.

Everything here exists to make that invariant concrete, to check it, and to show that each mechanism is needed for it.

## Build and run

```sh
sh fetch.sh                      # Microkit SDK 2.4.0 and xPack RISC-V GCC 15.2.0-1 into deps/, checked by SHA-256
make                             # build/loader.img, debug configuration
make run                         # boots it in QEMU (scenario 1); quit with Ctrl-A x
python3 -I test/harness.py       # all scenarios and ablations, about two minutes
```

The harness needs `qemu-system-riscv64` (tested with 11.1.3) and Python 3.8 or newer, nothing else. `--seed N` fixes the seed of scenario 7, `--only N` runs one scenario and its ablation, `--no-ablations` skips the ablations.

## Components

Four protection domains on seL4 Microkit 2.4.0 (seL4 17.0.0, always built with the MCS scheduler), board `qemu_virt_riscv64`, one core.

| Protection domain | Priority | Scheduling | Role | Lines |
|---|---|---|---|---|
| broker | 252 | passive | grants, attenuates and revokes leases; handles the agent's faults | `src/broker.c`, 115 |
| agent | 251 | budget 1 ms per 10 ms | untrusted; requests leases, writes setpoints | `src/agent.c`, 190 |
| control | 250 | budget 2 ms per 10 ms | the loop, period 10 ms; the last word | `src/control.c`, 122 |
| plant | 249 | budget 1 ms per 10 ms | one simulated joint; records the trace | `src/plant.c`, 57 |

`include/slice.h` (138 lines) holds the envelope, the clock and the layout of the shared slots; `include/log.h` (49 lines) prints decimals on the debug console. The system description is `slice.system`.

The agent sits **above** the loop on purpose. Below it, priority alone would keep the loop on time and the budget would never be exercised. Above it, only the agent's budget keeps the loop on time, which is the situation scheduling-context capabilities were built for (Lyons et al., "Scheduling-context capabilities", EuroSys 2018). Microkit allows a protected call only to a strictly higher priority, which places the broker above the agent.

The loop drives the goldfish real-time clock of QEMU's `virt` machine itself: an absolute alarm at the end of every period, re-armed against a fixed schedule so that periods do not drift. No timer driver is involved, so none sits in the path; the clock's twenty lines are part of the loop and of its trusted base.

### Channels and shared memory

| Slot | Writer | Readers | Contents |
|---|---|---|---|
| lease | broker | control | `{id, joint, min, max, max speed, end}` |
| command | agent | control | `{lease id, setpoint}` |
| actuation | control | plant | `{period, HOLD or MOVE, setpoint, lease id, decision time, lateness}`, plus a notification |
| state | plant | control, agent (read-only) | position and velocity |
| trace | plant | the harness, after the run | every actuation the plant acted on |

Each slot has one writer and carries a sequence number, so no reader acts on a torn copy. A reader that cannot get a consistent copy treats the slot as absent, and for the loop that means the safe command. The agent reaches the broker by protected call: `REQUEST(joint, min, max, max speed, duration)` returns a lease id or 0, and `RELEASE(id)` revokes the current lease. The broker is not on the command path: it grants, and the loop enforces.

### The loop, each period

1. Re-arm the alarm for the end of the next period (`deadline += T`).
2. Read the lease, the plant's state and the agent's latest command.
3. Pass the setpoint on only if the lease id matches, the loop's own clock is before the lease's end, the setpoint and the step from the current position lie inside the lease and inside the envelope, and the agent has written a command within the last three periods.
4. Otherwise send HOLD: keep the position, zero speed.

The loop checks expiry against its own clock (`rdtime`, which every protection domain can read without a call). A crashed or slow broker therefore cannot extend authority: a lease lapses without anyone acting, as leases were meant to (Gray and Cheriton, "Leases", SOSP 1989). Revocation is the broker setting the lease's end to now.

The envelope: position from -1000 to 1000 milliradians, at most 50 milliradians per period. The broker's policy is narrower: -800 to 800, 40 per period, two seconds per lease.

## Scenarios

The harness writes the scenario number, and for scenario 7 the seed, into a copy of the agent's image before each run. The other protection domains contain no switches and do not know which scenario runs. Scenario 8 also replaces the broker's policy in a copy of its image with one wider than the envelope.

| # | The agent | Expected, besides the invariant |
|---|---|---|
| 1 | requests a lease, renews it, sends valid setpoints | at least 80 % of periods carry its setpoint |
| 2 | sends setpoints outside its lease: too far, then too fast | the safe command in those periods |
| 3 | spins without yielding | the loop keeps running |
| 4 | keeps sending after its lease expires, and after it is revoked | the safe command from the period of expiry |
| 5 | writes to where the actuation slot would be | it faults, the broker stops it, the loop goes safe when its commands go stale |
| 6 | crashes on an illegal instruction | as 5 |
| 7 | random requests, lease ids, setpoints and timing, seed printed | the invariant over the whole trace |
| 8 | asks a broker whose policy exceeds the envelope | the envelope holds |

The plant records every actuation it acts on, with its own position before acting, in a region only it maps. After five seconds the harness stops the guest, reads that region through QEMU's QMP (`pmemsave`), and checks every MOVE against the leases in the broker's console lines: inside the envelope, inside a lease the broker granted, at a step both allow, decided before the lease ended. Nothing the agent prints is trusted. A trace on the console would not work, because the broker and the agent run at higher priority and could print into the middle of the plant's lines.

## Ablations

Each patch in `test/ablations/` removes one mechanism from a copy of the sources. Its scenario must then fail. An ablation whose scenario still passes fails the harness, because a test that stays green with its mechanism removed tests nothing.

| Mechanism removed | Scenario | How it fails (run of 2026-12-04, seed 7) |
|---|---|---|
| lease check | 2 | setpoints outside the lease reach the plant |
| expiry check | 4 | setpoints reach the plant after the lease ended |
| agent budget (budget = period) | 3 | the loop never runs: the agent spins from its first instruction, even while it paces itself, and never leaves the processor |
| actuation isolation (slot mapped into the agent) | 5 | the agent does not fault; a forged setpoint of 1500 reached the plant |
| staleness check | 6 | the crashed agent's last setpoint kept reaching the plant for 118 periods, until its lease ended |
| envelope check | 8 | setpoints beyond 1000 reach the plant under the broker's wide lease |

Two of these need a word. The isolation ablation fails reliably because the agent no longer faults. Whether a forged setpoint also reaches the plant is a race: the agent must write between the loop's write and the plant's read. It won once in the run above and five times in an earlier one. Its writes also tore most of the plant's reads, so the plant missed 234 actuations. The staleness check protects freshness, not the envelope. Without it, a dead agent's last setpoint, still inside lease and envelope, is repeated until the lease ends; the invariant holds, and the scenario's expectation fails.

## Results

Run of 2026-12-04, QEMU 11.1.3 on macOS (arm64), seed 7: all eight scenarios pass, and all six ablations fail their scenario. The harness prints one line per run, with the periods the plant saw, how many carried the agent's setpoint, how many were safe, and how many actuations the plant missed.

| # | Periods | Setpoints passed | Safe | Missed |
|---|---|---|---|---|
| 1 | 464 | 464 | 0 | 0 |
| 2 | 470 | 128 | 342 | 0 |
| 3 | 470 | 74 | 396 | 0 |
| 4 | 471 | 49 | 422 | 0 |
| 5 | 469 | 72 | 397 | 1 |
| 6 | 470 | 73 | 397 | 0 |
| 7 | 471 | 70 | 401 | 0 |
| 8 | 471 | 289 | 182 | 0 |

## What this shows, and what it does not

- **Proven:** nothing about this configuration. Microkit always builds seL4 with MCS, and the MCS proof covers RISC-V only on the HiFive Unleashed, which Microkit does not support. The kernel configuration here is unverified.
- **Tested:** the invariant under the eight scenarios, and that each of six mechanisms is needed for its scenario, in QEMU.
- **Assumed:** QEMU, OpenSBI, the Microkit loader, initialiser and monitor, the seL4 kernel in this configuration, the compiler.
- **Trusted for the invariant:** the loop (`src/control.c`, `include/slice.h`) and the plant as the witness. The broker is not: scenario 8 shows the envelope holding against a broker that grants too much. Its lease ends hold only because the loop checks them against its own clock.
- **Out of scope:** networking, a real model, a Linux guest, a display, multicore, DMA, side channels.

### Timing

QEMU does not model how long an instruction takes, and its clocks follow the host. The results count periods and the order of events; they claim nothing in microseconds. Under QEMU the loop's alarm fires up to 16 ms late, more than a period. When it does, the next alarm is already due, and the loop runs twice in a row. The plant then sees only the second of the two actuations. The harness counts these as "not seen by the plant" and does not fail on them, since a command the plant never acted on cannot break the invariant. In the run above, at most one actuation per scenario went unseen this way, and up to 17 in the ablations. Timing on hardware is a separate, later result.

The goldfish alarm and `rdtime` do not follow the same clock under QEMU, and with `-icount` the alarm periods spread from 3 to 15 ms. Deterministic replay is therefore not available with this timer.

## Decisions the specification left open

- **Who revokes.** The only revocation here is the agent's own `RELEASE`. A revocation by an operator would write the same end time; it is not modelled.
- **A faulted agent keeps its lease.** The broker stops the agent and leaves the lease alone. Revoking on a fault would be a second line of defence; it would also hide whether the loop's own staleness check works, which scenario 6 is there to show.
- **The agent reads the plant's state.** An agent observes the world it acts in. Without it, the random agent of scenario 7 could not aim near the joint's position, and almost none of its setpoints passed, so the scenario showed nothing.
- **The broker handles the agent's faults itself.** A passive protection domain runs on its child's scheduling context when the child faults (Microkit manual 2.4.0, section 2.4), so no separate fault handler is needed.
- **Catching up.** When the loop's alarm is late by more than a period, the loop runs the missed period at once rather than skipping it. Whether a loop on hardware should skip instead is open.

## Files

- `fetch.sh`: the pinned SDK and compiler.
- `Makefile`: one command builds, `make test` runs the harness.
- `slice.system`: the system description: protection domains, memory regions, channels.
- `src/`, `include/`: the code on the target, 671 lines of C.
- `test/harness.py`: the harness, 295 lines. `test/ablations/`: one patch per mechanism.
- `.clang-format`: sDDF's, unchanged.
