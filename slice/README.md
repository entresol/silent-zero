# The first slice: a lease at the loop

The paper's central claim in its smallest form. An untrusted agent may propose any motion. A small deterministic loop has the last word, and the agent's authority is limited in content and in time.

**Invariant (safety).** Every actuation the plant acts on is either the safe command (HOLD), or a setpoint inside the fixed safety envelope and inside the lease the broker granted most recently, at a step both allow, decided before that lease ended. A new grant ends the lease before it. When no such lease exists, the loop sends HOLD. This holds whatever the agent does, within the threat model below.

The loop decides once per period and the plant acts on that decision until the next one, so a setpoint decided just before a lease ends can govern the plant for one period after it, plus the loop's lateness.

**Liveness and freshness**, kept apart from the invariant: the loop keeps running however the agent behaves, and after the agent stops renewing its command, the loop sends HOLD within STALE_PERIODS + 1 periods (three plus one).

Everything here exists to make these properties concrete, to check them, and to show that each mechanism is needed.

## Build and run

```sh
sh fetch.sh                      # Microkit SDK 2.4.0 and xPack RISC-V GCC 15.2.0-1 into deps/, checked by SHA-256
make                             # build/loader.img, debug configuration: its kernel prints to the console
make run                         # boots it in QEMU (scenario 1), console only; quit with Ctrl-A x
python3 -I test/harness.py       # all scenarios and ablations on the release kernel, about two minutes
```

To see the inspector on a display, boot the slice behind the zOS loader: `make chain run-chain` in `../loader`. The harness needs `qemu-system-riscv64` (tested with 11.1.3 and 11.2.0) and Python 3.8 or newer, nothing else. `--seed N` fixes the seed of scenario 7, `--only N` runs one scenario and its ablation, `--no-ablations` skips the ablations.

## Components

Five protection domains on seL4 Microkit 2.4.0 (seL4 17.0.0, always built with the MCS scheduler), board `qemu_virt_riscv64`, one core.

| Protection domain | Priority | Scheduling | Role | Lines |
|---|---|---|---|---|
| broker | 252 | passive | grants, attenuates and revokes leases; handles the agent's faults | `src/broker.c`, 138 |
| agent | 251 | budget 1 ms per 10 ms | untrusted; requests leases, writes setpoints | `src/agent.c`, 190 |
| control | 250 | budget 2 ms per 10 ms | the loop, period 10 ms; the last word | `src/control.c`, 130 |
| plant | 249 | budget 1 ms per 10 ms | one simulated joint; records the trace | `src/plant.c`, 57 |
| inspector | 1 | budget 1 ms per 50 ms | shows on the display what the system is and does; reads only | `src/inspector.c`, 283 |

`include/slice.h` (172 lines) holds the envelope, the clock, and the layout of the shared slots and of the records the harness reads; `include/log.h` (49 lines) prints decimals on the debug console. The system description is `slice.system`.

The **inspector** is the system's window: it takes over the ram framebuffer the zOS loader drew its boot screen into and shows, four times a second, the protection domains as `slice.system` declares them (`gen_system.py` writes that table into the build, so the screen cannot show another system than the one that runs) and what the loop, the broker and the plant are doing: the loop's period and decision, the lease and when it ends, the joint's position against envelope and lease, and the counts of passed and held setpoints, grants, revocations and faults. It maps every slot and both records read-only and writes to nothing but its own display (QEMU's fw_cfg device, the framebuffer and a canvas). It runs at the lowest priority on a budget of 1 ms per 50 ms and gives the rest back with `seL4_Yield`, so whatever it does, the scheduler keeps it from delaying the loop; scenario 9 shows that it can fault without consequence for the others. It draws with the boot screen's code (`../splash/draw.h`) and its own glyph tables (`include/inspector_glyphs.h`, from `../splash/gen_glyphs.py --inspector`), in the same four shades. Without a display it draws nothing and stops.

The agent sits **above** the loop on purpose. Below it, priority alone would keep the loop running and the budget would never be exercised. Above it, only the agent's budget keeps the loop running, which is the situation scheduling-context capabilities were built for (Lyons et al., "Scheduling-context capabilities", EuroSys 2018). Microkit allows a protected call only to a strictly higher priority, which places the broker above the agent.

The loop drives the goldfish real-time clock of QEMU's `virt` machine itself: an absolute alarm at the end of every period, re-armed against a fixed schedule so that periods do not drift. No timer driver is involved, so none sits in the path; the clock's twenty lines are part of the loop and of its trusted base.

### Channels and shared memory

| Slot | Writer | Readers | Contents |
|---|---|---|---|
| lease | broker | control, inspector | `{id, joint, min, max, max speed, end}` |
| command | agent | control, inspector | `{lease id, setpoint}` |
| actuation | control | plant, inspector | `{period, HOLD or MOVE, setpoint, lease id, decision time, lateness}`, plus a notification |
| state | plant | control, agent, inspector | position and velocity |
| trace | plant | inspector; the harness, after the run | every actuation the plant acted on |
| ledger | broker | inspector; the harness, after the run | every grant, revocation and agent fault, with its time |

Every reader maps its slots read-only.

Each slot has one writer and carries a sequence number, so no reader acts on a torn copy. A reader that cannot get a consistent copy treats the slot as absent, and for the loop that means the safe command. The agent reaches the broker by protected call: `REQUEST(joint, min, max, max speed, duration)` returns a lease id or 0, and `RELEASE(id)` revokes the current lease. The broker is not on the command path: it grants, and the loop enforces.

### The loop, each period

1. Re-arm the alarm for the end of the next period (`deadline += T`).
2. Take the decision time from its own clock, then read the lease, the plant's state and the agent's latest command. Taking the time first means a revocation that arrives during the reads cannot be missed: the copy the loop holds was valid at the time it decided.
3. Pass the setpoint on only if the lease id matches, the decision time is before the lease's end, the setpoint lies inside the lease and inside the envelope, the step lies inside both speed limits, and the agent has written a command within the last three periods. The step is measured from the plant's reported position and, if the previous actuation was a MOVE, from that setpoint too, because the plant may have acted on it without having reported yet.
4. Otherwise send HOLD: keep the position, zero speed.

The loop checks expiry against its own clock (`rdtime`, which every protection domain can read without a call). A crashed or slow broker therefore cannot extend authority: a lease lapses without anyone acting, as leases were meant to (Gray and Cheriton, "Leases", SOSP 1989). Revocation is the broker setting the lease's end to now.

The envelope: position from -1000 to 1000 milliradians, at most 50 milliradians per period. The broker's policy is narrower: -800 to 800, 40 per period, two seconds per lease.

## Scenarios

The harness writes the scenario number, and for scenario 7 the seed, into a copy of the agent's image before each run. The other protection domains contain no switches and do not know which scenario runs. Scenario 8 also replaces the broker's policy in a copy of its image with one wider than the envelope; scenario 9 lets the agent behave as in 1 and sets a switch in a copy of the inspector's image.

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
| 9 | behaves as in 1, while the inspector, after its third picture, writes to the lease slot it may only read | the inspector stops there, the loop as in 1 |

The plant records every actuation it acts on, with its own position before acting, in a region only it may write. The broker records every grant, revocation and fault in a ledger only it may write; the inspector reads both. After five seconds the harness stops the guest, reads both regions through QEMU's QMP (`pmemsave`), and checks every MOVE against the ledger. The tests run the release kernel, which has no console, so the harness reads nothing else. The console was never sound evidence anyway: in the debug build every protection domain can print to it, and an agent that printed a fake grant line once made a broken loop pass an earlier version of the harness. Scenario 3 also takes its evidence from memory: the trace shows the agent commanding and then falling silent early in the run, the ledger shows its one lease and no fault. An agent has no way to block, so an agent that is silent and has not faulted is spinning. Every run boots with a ram framebuffer, so the inspector draws throughout, and the harness also reads the inspector's status from memory (the page after its picture, at a fixed address): every run must show at least two pictures, and scenario 9 exactly three, the write attempted and never got past.

## Ablations

Each patch in `test/ablations/` removes one mechanism from a copy of the sources. Its scenario must then fail, and fail for the reason the mechanism exists: the harness names the failure each ablation must show, and an ablation that passes, or fails only for another reason, fails the harness. Patches apply without fuzz.

| Mechanism removed | Property | Scenario | The failure it must show (release kernel, run of 2026-12-04, seed 7) |
|---|---|---|---|
| lease check | safety | 2 | invariant broken, outside the lease: 74 periods |
| expiry check | safety | 4 | invariant broken, after the lease ended: 395 periods |
| envelope check | safety | 8 | invariant broken, outside the envelope: 188 periods |
| staleness check | freshness | 6 | the crashed agent's last setpoint reached the plant in 121 periods after the fault |
| agent budget (budget = period) | liveness | 3 | the loop never ran: 0 periods |
| actuation isolation (slot mapped into the agent) | safety, by a race | 5 | the agent did not fault |

Three of these break the invariant itself. The staleness check protects freshness: without it, a dead agent's last setpoint, still inside lease and envelope, is repeated until the lease ends. The invariant holds; the scenario's expectation fails. The budget ablation shows total starvation, not lateness. The agent spins from its first instruction, even while it paces itself, so with a full budget it never leaves the processor. The isolation ablation fails on the missing fault, which shows that the mapping is the barrier but is close to restating it. Whether a forged setpoint also reaches the plant is a race: the agent must write between the loop's write and the plant's read. Forged setpoints of 1500 reached the plant in seven periods in the run above, and its writes tore most of the plant's reads. Isolation and budget re-demonstrate known seL4 properties and are sanity checks; the lease, expiry and envelope checks are what the slice is about.

Not every check has its own ablation. The lease-id match, the `id == 0` test, the joint check and the sequence numbers of the slots are exercised by scenario 7's random lease ids and by scenarios 2 and 4, but no patch removes them and shows a failure.

## Sizes

Every part of the system, ours and what we use, is counted in bytes in [`SIZES.md`](../SIZES.md) at the root of the repository. `make sizes` (or `python3 -I sizes.py`) builds the release configuration and the loader in front of it and rewrites that file; `python3 -I sizes.py --check` says whether it still holds.

## Results

![Joint position over the loop's periods in three runs: a lease expires and a second is revoked, and the loop holds from that period on; the same run without the expiry check, where the joint keeps moving; a broker granting beyond the envelope, where the joint stops at the envelope](figure/lease.svg)

The figure is drawn from the same evidence the harness checks: the plant's trace and the broker's ledger, read from the guest's memory. `python3 -I test/figure.py run` repeats the three runs (release kernel, seed 7) into `figure/runs.json` and draws `figure/lease.svg`; `render` redraws it from the JSON without QEMU. Its horizontal axis counts periods, for the reasons under Timing.

Run of 2026-12-04 on the release kernel, QEMU 11.1.3 on macOS (arm64), seed 7: all eight scenarios pass, and all six ablations fail for their mechanism. The harness prints one line per run, with the periods the plant saw, how many carried the agent's setpoint, how many were safe, and how many actuations the plant missed.

| # | Periods | Setpoints passed | Safe | Missed |
|---|---|---|---|---|
| 1 | 470 | 469 | 1 | 0 |
| 2 | 471 | 128 | 343 | 0 |
| 3 | 469 | 74 | 395 | 0 |
| 4 | 468 | 51 | 417 | 2 |
| 5 | 470 | 74 | 396 | 0 |
| 6 | 469 | 74 | 395 | 0 |
| 7 | 470 | 67 | 403 | 0 |
| 8 | 469 | 277 | 192 | 0 |

A fixed seed fixes the agent's choices, not the run: QEMU's timing follows the host, so the counts differ from run to run. Two earlier full runs on the debug kernel, with seeds 7 and 424242, also passed every scenario and failed every ablation for its mechanism; with seed 424242, scenario 7 passed 30 setpoints and kept 435 periods safe, and up to 8 actuations per scenario went unseen.

## What this shows, and what it does not

- **Proven:** nothing about this configuration. seL4 17.0.0 lists RISC-V MCS as a verified configuration: 64-bit, no FPU, no fast path, platform `hifive`, and "a proof of functional correctness from abstract specification to C level has been completed". What is still in progress is the MCS proof for AArch64, and the document expects "small API changes" "while verification is ongoing" ([CAVEATS.md of seL4 17.0.0](https://github.com/seL4/seL4/blob/17.0.0/CAVEATS.md), sections "Implementation Correctness" and "MCS"; the exact configuration is `configs/RISCV64_MCS_verified.cmake`). The kernel here lies outside it: platform `qemu-riscv-virt`, built by Microkit with the FPU enabled, and for `make run` in the debug configuration, which prints.
- **Tested:** the invariant, freshness and liveness under the eight scenarios, and that each of six mechanisms is needed for its scenario, in QEMU.
- **Assumed:** QEMU, OpenSBI, the Microkit tool (which turns `slice.system` into the capabilities isolation rests on), its loader, initialiser and monitor, libmicrokit, the seL4 kernel in this configuration, the compiler.
- **Trusted for the invariant:** the loop (`src/control.c`, 130 lines, with `include/slice.h`, 172) and libmicrokit linked into it; the broker for what a lease is (its id, range and end), though not for the envelope, which scenario 8 shows holding against a broker that grants too much; and, as witnesses, the plant (57 lines), the broker's ledger and the harness (322 lines). A broker that publishes wrong ids or end times, or crashes, is not tested.
- **Threat model:** the agent may run any code in its protection domain and use any capability it holds, including any system call number. The debug kernel has system calls that no capability guards: an agent that calls `seL4_DebugHalt` there stops the whole system. The tests therefore run the release kernel, which does not have them. There, the same system call from the agent is a fault: in a check on 2026-12-04 the broker received it and stopped the agent, and the loop ran on for all 470 periods of the run. `make run` still boots the debug kernel, for people to watch; it makes no claim.
- **Out of scope:** networking, a real model, a Linux guest, a display, multicore, DMA, side channels; a stalled broker, an agent that floods the broker with requests, and an agent that sabotages a slot's sequence number (a liveness attack) are not tested.

### Timing

QEMU does not model how long an instruction takes, and its clocks follow the host. The results count periods and the order of events; they claim nothing in microseconds. Under QEMU the loop's alarm fired up to 16 ms late in our runs, more than a period. When it does, the next alarm is already due, and the loop runs twice in a row. The plant then sees only the second of the two actuations. The harness counts these as "not seen by the plant" and does not fail on them, since a command the plant never acted on cannot break the invariant. The liveness check is correspondingly weak: at least 300 of about 470 periods in five seconds. Under load the count of unseen actuations grows; one run of scenario 1 on a busy host missed 26. Timing on hardware is a separate, later result.

The goldfish alarm and `rdtime` do not follow the same clock under QEMU, and with `-icount` the alarm periods spread from 3 to 15 ms. Deterministic replay is therefore not available with this timer.

## Decisions the specification left open

- **Who revokes.** The only revocation here is the agent's own `RELEASE`. A revocation by an operator would write the same end time; it is not modelled.
- **A faulted agent keeps its lease.** The broker stops the agent and leaves the lease alone. Revoking on a fault would be a second line of defence; it would also hide whether the loop's own staleness check works, which scenario 6 is there to show.
- **The agent reads the plant's state.** An agent observes the world it acts in. Without it, the random agent of scenario 7 could not aim near the joint's position, and almost none of its setpoints passed, so the scenario showed nothing.
- **The broker handles the agent's faults itself.** A passive protection domain runs on the caller's scheduling context for a protected call and on its child's when the child faults (Microkit manual 2.4.0, section 2.2.2), so no separate fault handler is needed. The broker stops the agent with `microkit_pd_stop`.
- **Catching up.** When the loop's alarm is late by more than a period, the loop runs the missed period at once rather than skipping it. Whether a loop on hardware should skip instead is open.

## Files

- `fetch.sh`: the pinned SDK and compiler.
- `Makefile`: one command builds, `make test` runs the harness.
- `slice.system`: the system description: protection domains, memory regions, channels.
- `src/`, `include/`: the code on the target, 736 lines of C.
- `test/figure.py`, `figure/`: the figure above, its script and the data of its three runs.
- `test/harness.py`: the harness, 322 lines. `test/ablations/`: one patch per mechanism.
- `.clang-format`: sDDF's, unchanged.
