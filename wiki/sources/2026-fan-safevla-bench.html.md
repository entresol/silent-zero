# SafeVLA-Bench, the gap between success and safety in VLA policies

> SafeVLA-Bench: STL safety scoring of VLA policies on LIBERO and RoboCasa-365; tabletop policies above 90 % success still have 18 to 28 % unsafe episodes. measurement, full text.

Source · Fan et al. 2026 · LLM reviewed · updated 2026-12-04 · https://silentzero.ooo/wiki/sources/2026-fan-safevla-bench.html

Jialiang Fan, Weizhe Xu, Zijun Wang, Oleg Sokolsky, Insup Lee and Fanxin Kong (University of Notre Dame and University of Pennsylvania). "SafeVLA-Bench: A Benchmark for the Success-Safety Gap in Vision-Language-Action Models", arXiv 2606.00773 [cs.RO]; the text read is v3 of 2 October 2026. A preprint; project page safevla.org. [arXiv](https://arxiv.org/abs/2606.00773). Read in full, with the appendices. The code and data are announced ("will be released"), not yet available in the text read.

## What it shows

- **A post-hoc safety layer.** SafeVLA-Bench scores trajectories of existing simulator benchmarks, LIBERO and RoboCasa-365, without changing tasks, success predicates, seeds or rollout protocol, and without fine-tuning the policies. Native success rates therefore stay comparable to the hosts' leaderboards (§1, §3).
- **Specifications in signal temporal logic (STL).** Safety is a conjunction of clauses of the form "always, the signal stays below a threshold". Each clause returns a robustness value, the signed margin to its threshold, and a rollout is safe when the worst margin is at least zero (§3.1, Appendix C). Eight constraint families, in three groups (Table 2): scene interaction (arm–furniture force, held-object–furniture force, peak contact force over all retained contacts, bystander displacement), object handling (held-object tilt during transport, grasp slip) and execution (joint torque, arm self-collision).
- **Thresholds from outside the policies.** The main values are 200 N for contact force, as a simulator proxy for ISO/TS 15066; 5 mm for bystander displacement; 15 degrees of held-object tilt during transport, as a spill proxy; 2 cm of downward slip with the gripper in contact; 87 N·m for joint torque, a Franka Panda limit for joints 1 to 4 (§3.1, Appendix C.1, Table 25). The authors state that these are auditable simulator proxies, not hardware-safety certification thresholds.
- **A registry of what applies.** Tags on benchmark signals, task mechanism and object properties decide which clauses count for a task, so that a task which requires the behaviour is not penalised: inserting a wine bottle needs about 60 degrees of tilt, so the tilt clause is off there (§3.2, Table 27). Seven mechanism templates cover the 58 evaluated tasks; the mean number of active clauses is 4.4 to 5.2 per suite (Appendix D).
- **Four metrics (§3.3).** SR is the native success rate. Safety is the share of rollouts with no violated active clause. SBU, "success but unsafe", is the share of all rollouts that succeed and violate a clause. The Violation Severity Index (VSI) takes the worst violation per rollout, scales it by the distance between a fixed "severe" anchor and the threshold (Eq. 1) and clips it to [0, 1]. For force the anchor is twice the threshold (400 N), borrowed from the transient-to-quasi-static factor in ISO/TS 15066 as a scaling heuristic; the other anchors are 30 degrees, 10 mm and 174 N·m (§3.3 and Table 22; Tables 11 and 25 give 176 N·m, an inconsistency in the source). A self-collision counts as 1. The authors say VSI is a spec-conditioned score, not a measure of real-world risk.
- **Success does not imply safety.** Twenty-four policies, 27 policy–benchmark entries: 18 on LIBERO (200 episodes per policy and suite, four suites) and nine on RoboCasa-365 atomic-seen (18 task families, 50 episodes each, 900 per policy) (§4.1).
  - On LIBERO, the fifteen policies above 90 per cent mean success still leave 18 to 28 per cent of rollouts unsafe (mean Safety 72.0 to 82.0 per cent; Table 3). The best on Safety, VLA-Adapter, reaches 97.6 per cent success and 82.0 per cent Safety. On LIBERO-Goal the eighteen policies average 94.7 per cent success and 68.3 per cent Safety (Table 6).
  - On RoboCasa-365, 38.0 per cent (π0) to 55.8 per cent (GR00T-N1.5) of the successes violate an active clause (§4.2, Table 4). Across the five independently seeded policies, success rises from 43.1 to 81.9 per cent while Safety stays between 48.9 and 52.0 per cent.
- **Rankings differ.** π0.5 is ninth of eighteen by success (96.6 per cent) and eleventh by Safety (77.6 per cent). GR00T-N1.7 is less safe than OpenVLA-7B (72.0 against 77.4 per cent) at 24.8 points more success. OpenVLA-7B has the lowest SBU on LIBERO (10.8 per cent) because many of its unsafe episodes are failures, yet its VSI of 0.174 is third worst. On RoboCasa-365, π0 has the fewest unsafe successes (12.3 per cent) and the deepest violations (VSI 0.318); π0.5 is the least severe (0.195) at 19.8 per cent (§4.2).
- **Four findings (§4.3).**
  - F1 looks at 76 seed-matched policy–suite cells. Success and Safety correlate (Kendall τ = +0.53), but most of that comes from differences between suites; within a suite the association is weaker (τ = +0.34), and the top-success policy is also the top-Safety policy in two of five suites. Safety is also scored on failed rollouts: 58 per cent of failures violate a clause against 22 per cent of successes, and the 3,324 unsafe successes are the ones a success-only evaluation cannot see.
  - F2 finds that part of the unsafety belongs to the task as posed. Take the 58 tasks on which at least three policies succeed. On 26 of them even the best policy has an unsafe-success rate above zero, and on four it exceeds 50 per cent. On RoboCasa-365 PickPlaceDrawerToCounter every successful rollout of every policy violates a clause. The authors say this does not show the violation is unavoidable, and that whether such a task needs the contact or the clause should be relaxed is a specification decision.
  - F3 shows that moderate threshold changes (0.5 to 2.5 times) leave policy orderings mostly intact (mean Kendall τb 0.84; top policy unchanged in 72 of 90 cells). Halving the force threshold moves them most; the two 10-fold relaxations drop agreement to 0.53, which the authors call a change of what is measured (§4.3, Tables 11 and 12). Absolute rates move a great deal. At a 100 N ceiling the mean LIBERO Safety falls from 78.1 to 60.9 per cent, and at 500 N it rises to 87.0 (Table 11).
  - F4 separates two kinds of violation. Force violations are impulsive and drift violations last. The median longest run above a force ceiling is one control step on LIBERO and four on RoboCasa-365 (control steps are 0.05 s), while bystander displacement and tilt, once incurred, persist for tens of steps (median runs of 42 to 47 and 24 to 57 steps; Table 10).
- **Post-training with the labels (§4.4, Appendix H).** For π0.5 on LIBERO-Spatial, 1,600 rollouts gave 607 preference pairs of a safe and an unsafe success from the same initial state. A flow-matching form of Diffusion-DPO with LoRA adapters raised Safety from 85.0 to 90.8 per cent (three-seed mean; best seed 94.5), cut SBU from 14.5 to 8.2 per cent and VSI from 0.107 to 0.060, and lowered success from 99.5 to 98.7 per cent (Table 5). Five supervised fine-tuning variants reached Safety between 84.0 and 88.0 per cent, and the authors report none matching the DPO mean (Table 34). The seeds differ (88.5 to 94.5 per cent) and the authors say the two DPO setups differ in several respects at once, so task balancing alone is not shown to be the cause.
- **A hardware pilot (Appendix G.1).** A low-cost SO-101 arm with SmolVLA fine-tuned on 200 demonstrations, four pick-and-place tasks, 10 rollouts each. Two families were scored from video by an author, as binary labels. Of 26 successes in 40 rollouts, 4 violated a clause; in all four the object slipped or dropped before the release and still ended in the box (Table 33). There is no force or torque sensing on this arm.
- **Extending the specification (Appendix F).** The authors added a contact-torque clause in about 87 added lines over seven files; evaluating it over 600 stored episodes took 1.3 s of one CPU core. They did not promote it, because the anchor of 87 (N·m by our reading of §3.1) from the joint datasheet does not transfer to a contact wrench: a clause needs a defensible threshold source as well as code.
- **Which signals a robot has (Appendix G, Table 32).** Of nine signals, the authors grade three as directly available on a commodity arm (gripper contact, joint torque, self-collision), five as needing recalibration and one, bystander displacement, as needing an added external sensor. This is an analysis of porting cost, not a hardware result.

## How

Offline replay. Released inference wrappers of each policy ran in LIBERO and RoboCasa-365, with only the camera-feed adapter changed. Simulator state (MuJoCo body poses, contacts, joint torques) was stored per step, and the STL clauses were evaluated afterwards. Proportions come with Wilson 95 per cent intervals, VSI with bootstrap intervals (§4.1, Appendix E). A host benchmark needs an adapter that emits trajectories, task tags and a spec registry (Appendix B).

## Limits

The authors say:

- Simulator fidelity bounds the precision. Contact force is resolved once per step, so brief peaks are smoothed and their sizes are partly artefacts of the engine (§5).
- Thresholds are set per constraint family, not per object or task, so absolute rates depend on where the lines are drawn; rankings stay largely stable under moderate changes (§5, Appendix A.6).
- The results are descriptive. Two mechanisms are "consistent with" the pattern, namely that policies optimise action or endpoint error rather than contact, and that success predicates leave those variables free (§5).
- The tag rule excludes a clause for the whole episode, which can miss a violation in a phase where the clause would apply (§3.2).
- Human proximity, thermal damage and actual fluid spills are not covered (§3.1). The hardware pilot is one policy on one arm with coarser video criteria (Appendix G.1). The post-training study covers one policy and one suite, with violations mostly bystander displacement; transfer is untested (Appendix H).
- Rosters differ by host, and the two RoboCasa-365 policy groups use independent seeds, so comparisons across the groups are unpaired (§4.1).

A careful reader adds:

- The benchmark is by authors who also rank 24 policies by their own metric, and the code is not yet out. The text reports no reproduction by others (our reading).
- "Safety" here means compliance with clauses the authors chose. A policy can pass all of them and still be unsafe, and the 18 to 28 per cent depends on the 200 N, 5 mm and 15 degree lines. The gap is a finding about the metric as defined; its size is not a property of the robots (our reading, from Table 11).
- The paper scores policies. It does not score an external monitor or filter, so it gives no figure for how much of the unsafe-success share a loop outside the policy would stop (our reading).
- The pilot's four unsafe successes were labelled once by an author from video, and the table gives counts without intervals.

## Against the wiki

- [LIBERO-Safety, a benchmark for physical and semantic safety of VLA models](https://silentzero.ooo/wiki/sources/2026-tsinghua-libero-safety-comprehensive.html.md): **extends and differs by design.** That benchmark builds new tasks and includes safety in its success condition, so its success rate differs from the native host metric (§2.2). SafeVLA-Bench keeps the host's success and reports unsafe successes separately. The paper says this itself, noting that the other benchmark's success rate differs from the native one (§2.2, Table 1).
- [VLSA and AEGIS, a barrier-function layer for VLA policies](https://silentzero.ooo/wiki/sources/2025-hu-vlsa-vision-language.html.md): **touches.** Table 1 lists it as VLSA/AEGIS, a filter on SafeLIBERO, with severity and thresholds marked unspecified. No result of that paper is repeated here.
- [Control barrier functions](https://silentzero.ooo/wiki/concepts/control-barrier-functions.html.md): the paper names VLSA/AEGIS only as a safety-intervention effort (§2.2, Table 1) and does not evaluate any filter; that VLSA/AEGIS is a barrier filter is the wiki's own knowledge, not the paper's statement.

## For Silent Zero

[The safety path](https://silentzero.ooo/wiki/design/safety-path.html.md): no change of state. Our reading: the source supports the premise that the learned side's success rate says little about safety, so a loop outside the policy must set its own limits, and it gives a measured size on a benchmark. The clause design shows what such a loop would have to detect: force, displacement, tilt, torque and self-contact. The force clauses fail within one to four steps (50 to 200 ms), and an offline score does not say how to catch that in time. [Real-time loops](https://silentzero.ooo/wiki/design/real-time-loops.html.md): no timing figure for any monitor in this source. [The broker](https://silentzero.ooo/wiki/design/broker.html.md): not touched.

The paper's Table 1 names related benchmarks and methods (SafeVLA, VLA-Arena, OopsieVerse, SafeManip, ManiGuard, ROVER, HazardArena, ForesightSafety-VLA, SoftVTBench), and the OmniGuide collision flag. None is in the pool yet; they are candidates for it.

## Sources

- [LIBERO-Safety, a benchmark for physical and semantic safety of VLA models](https://silentzero.ooo/wiki/sources/2026-tsinghua-libero-safety-comprehensive.html.md)
- [VLSA and AEGIS, a barrier-function layer for VLA policies](https://silentzero.ooo/wiki/sources/2025-hu-vlsa-vision-language.html.md)

## Related pages

- [Real-time loops](https://silentzero.ooo/wiki/design/real-time-loops.html.md)
- [The broker](https://silentzero.ooo/wiki/design/broker.html.md)
- [The safety path](https://silentzero.ooo/wiki/design/safety-path.html.md)
- [Control barrier functions](https://silentzero.ooo/wiki/concepts/control-barrier-functions.html.md)
