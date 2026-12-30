---
type: concept
status: reviewed
sources: [2026-yu-safe-night-vla, 2025-hu-vlsa-vision-language, 2026-park-your-model-already, 2026-agarwal-multi-link-safety, 2026-tsinghua-libero-safety-comprehensive, 2026-unverified-silent-failures-physical, 2026-cao-anytime-valid-runtime, 2026-carvalho-presage-predictive-rerouting]
short: Filter keeping a robot inside safe states
updated: 2026-12-30
---

# Control barrier functions

A control barrier function (CBF) turns "stay away from the obstacle" into a condition on a robot's commanded motion. The safe states form the set where a function h(x) is at least zero. A quadratic program picks the control closest to the policy's nominal command that still satisfies the condition that h may fall no faster than a rate set by a design function (ḣ ≥ −α(h)). If the robot starts inside the set, the condition keeps it there ([[2025-hu-vlsa-vision-language]], §III, §IV-C). Used as a safety filter between a learned policy and the arm, it leaves the policy's action untouched when no risk is near and corrects it otherwise.

## State, December 2026

Six papers in the wiki put a CBF filter behind a frozen policy, five of them a vision-language-action policy; three were evaluated in simulation first:

- AEGIS builds the obstacle from a vision-language model and a detector (a later paper describes such filters as running them once per episode); its theorem holds if perception is accurate and the ellipsoids enclose the obstacle ([[2025-hu-vlsa-vision-language]]).
- KNOWS reads the target from the policy's attention at every step and tracks obstacles; its collision rate with moving obstacles is lower than a once-per-episode baseline's ([[2026-park-your-model-already]]).
- A multi-link variant guards wrist and forearm and tracks a moving hazard by optical flow ([[2026-agarwal-multi-link-safety]]).
- A benchmark paper adds a variant that filters a whole action chunk at each chunk boundary, with a distance-based barrier and soft constraints; its evidence is one real-robot demonstration, and the benchmark itself scores policies, not filters ([[2026-tsinghua-libero-safety-comprehensive]], appendix).
- A thermal-perception policy with a joint-space filter on a Franka arm: the barrier is on link spheres against a box, the tabletop and a wall that the authors modelled, not perceived; the paper states no theorem and reports success rates, not collision counts, with the filter raising mirror rejection of the full model from 4 to 15 of 20 trials in normal light, scored on the first predicted step ([[2026-yu-safe-night-vla]], Table II).
- A whole-arm filter under frozen diffusion, flow-matching and VLA policies: it puts a barrier on every link and the carried object, predicts the obstacle's motion at constant velocity over a horizon and reroutes the arm instead of braking; on Diffusion Policy with a moving human arm it took safe success (task done, no collision) from 20.5 to 61.5 per cent in simulation, with task success falling from 84.6 to 61.5, and collisions fall to 0.0 per cent in that pick-and-place task when the filter gets the exact obstacle pose ([[2026-carvalho-presage-predictive-rerouting]], Table 7). Its Proposition 1 holds for the commanded configurations under stated premises (exact obstacle pose that encloses the obstacle, constant-velocity motion, a joint controller that follows within a step), and with simulated perception collisions return, up to 14.1 per cent on its stress set (Table 16). The nine real-robot runs report no collision counts.

In the first three, the guarantee is conditional on a geometry that perception supplies, and each reports collisions that remain; the chunk-level filter reports neither a guarantee beyond the statement that its constraint enforces forward invariance nor collision counts. None proves the filter, its perception or the controller below it. The thermal-perception paper adds that a blocked policy often keeps proposing similar actions, so being stopped and colliding can end in the same task failure ([[2026-yu-safe-night-vla]], §V-B). A literature review names the same weakness: the guarantees weaken when state estimates are stale, the dynamics model is wrong or the action representation differs from the one the proof assumes ([[2026-unverified-silent-failures-physical]], §11). When no safe action exists the systems differ: one executes the nominal action, one stops ([[2026-agarwal-multi-link-safety]], [[2026-park-your-model-already]]).

A seventh paper monitors the certificate instead of filtering: it tests closed-loop data for evidence that a learned barrier's drift condition no longer fits, with a stated false-alarm bound, and stops the arm on an alarm; in simulation it cut unsafe trajectories of a π0.5 policy under injected faults from 46.11 to 10.56 per cent ([[2026-cao-anytime-valid-runtime]], Table 2). The authors prove a false-alarm bound; detection power and delay are left to future work (§6).

## Related

[[safety-path]], [[simplex]], [[action-chunking]], [[real-time-loops]].

## Open questions

- Whether a barrier filter can be made independent of the learned side's perception, so that it fits the safety path's rule that the loop owns its sensors.
- Whether a filter's guarantee can be stated against a model of the plant, with the tracking error of the controller below included.
