# Anytime-valid monitoring of learned barrier certificates

> A sequential test that audits a learned barrier certificate from closed-loop runs; a protective stop on alarm cut unsafe VLA rollouts from 46.11 to 10.56 per cent in simulation. test, read in part.

Source · LLM reviewed · updated 2026-11-29 · https://silentzero.ooo/wiki/sources/2026-cao-anytime-valid-runtime.html

Zhipeng Cao, Taoran Wu, Weiru Cui, Luke Ong and Bai Xue, "Anytime-Valid Runtime Monitoring of Learned Barrier Certificates", arXiv [2610.27726](https://arxiv.org/abs/2610.27726), version 2 of 9 November 2026. A preprint, not peer-reviewed. Read: the main text, the conclusion and parts of the appendices; the proofs and most appendix tables were not read, and no claim below rests on them.

## What it shows

- **The problem.** A barrier certificate is a function whose expected value does not rise along trajectories; when it is learned from data, it can stop holding after deployment because the dynamics changed. The authors do not try to verify it completely. They audit it from observed closed-loop runs and raise an alarm when the evidence says it no longer fits (Introduction).
- **The monitor.** Each step's change in the barrier value becomes a betting factor; their product is a nonnegative test supermartingale. The authors claim a finite-sample bound on false alarms, valid at any stopping time within an episode, and a time-varying scaling of the alarm boundary for a fixed horizon. The proofs were not read (Abstract, Theorems 1 to 3).
- **What an alarm means.** Remark 5 says the monitor detects evidence against the barrier condition, not an approaching unsafe state; a trajectory can move toward the unsafe region without an alarm while the condition still fits the data.
- **Benchmarks.** On the benchmark systems, some with valid and some with invalid certificates, alarm rates stayed below the bound for the valid ones in the tested settings, and the invalid ones raised alarms; the authors warn that a low alarm rate does not by itself show a certificate valid (Table 1; for the permissive setting the bound is 13.6% and the highest observed rate for the better of two betting rules was 3.5%, §5.1).
- **A VLA rollout.** A pretrained π0.5 policy does three LIBERO tasks with six injected faults (command rotations, an actuator dead zone, constant forces of 10 or 25 N). Without a stop, 46.11% of the 180 faulty trajectories left a workspace box; with a protective stop at the alarm, 10.56%; the alarm rate was 76.11%, and task completion fell from 6.67% to 5.56% (Table 2). The same table reports that a fitted correction of the policy's action outputs, from data collected in the runs, lifted completion on the faulty trajectories to 56.11% (§5.4.2). Per-step cost: 0.43 ms in the abstract, 0.42 ms for barrier evaluation in §5.4.
- **Sensitivity to settings.** A less sensitive alarm boundary alarms later, and the stop prevents fewer exits: unsafe trajectories with the stop rise from 10.56% to 22.22% and to 36.11% for the two less sensitive settings (§5.4.1, Appendix D, Table 6).

## How

Simulation. Systems 1 to 3 ran on an Apple M4 Pro machine. The VLA ran on a server with three A100 GPUs: π0.5 on the GPU through LeRobot, the LIBERO simulator, the barrier and the monitor on the CPU. The "unsafe" state is leaving a box set by the authors. No physical robot appears in the text read.

## Limits

The authors list future work: partial observability, continuous time (a trajectory can cross the boundary between two samples and be missed) and the link between a violated condition and detection delay (§6). The VLA runs use the setting the authors chose for earlier alarms (a larger false-alarm bound than the standard one). A careful reader adds: the guarantee is about false alarms under the assumption that the certificate holds, and says nothing about missed detections; the fault set is six hand-picked faults; the safe set for the VLA task is a box the authors chose, and the barrier is a network they trained on fault-free runs of the frozen policy; the monitor and the stop are statistical, not verified.

## Against the wiki

- [Control barrier functions](https://silentzero.ooo/wiki/concepts/control-barrier-functions.html.md): **extends**. Another barrier-based paper in the wiki, but it monitors the certificate instead of filtering the action.
- [Simplex architecture](https://silentzero.ooo/wiki/concepts/simplex.html.md), [The safety path](https://silentzero.ooo/wiki/design/safety-path.html.md): **extends**. It supplies a trigger that says when the learned certificate is unsupported; the fallback (here a protective stop) is the authors' choice. The multi-candidate Simplex paper ([context-dependent regions of attraction for a multi-candidate Simplex](https://silentzero.ooo/wiki/sources/2026-jager-context-dependent-runtime.html.md)) addresses the switching side.
- [Real-time loops](https://silentzero.ooo/wiki/design/real-time-loops.html.md): related only by cost; the figure is a per-step cost on a CPU in simulation.

## For Silent Zero

[The safety path](https://silentzero.ooo/wiki/design/safety-path.html.md): no change of state. Our reading: it fits the paper's position that the safe side must not rest on a learned part being right, because it treats a learned certificate as something that can silently fail. It does not meet the rule that the loop relies on nothing the learned side controls, since its statistic is computed from the learned side's trajectories and its barrier is learned; and the monitor itself is not verified.

## Related pages

- [Real-time loops](https://silentzero.ooo/wiki/design/real-time-loops.html.md)
- [The safety path](https://silentzero.ooo/wiki/design/safety-path.html.md)
- [Control barrier functions](https://silentzero.ooo/wiki/concepts/control-barrier-functions.html.md)
- [Simplex architecture](https://silentzero.ooo/wiki/concepts/simplex.html.md)
- [context-dependent regions of attraction for a multi-candidate Simplex](https://silentzero.ooo/wiki/sources/2026-jager-context-dependent-runtime.html.md)
