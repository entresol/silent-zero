---
type: source
id: 2026-carvalho-presage-predictive-rerouting
status: reviewed
read: partial
kind: measurement
sources: [2026-carvalho-presage-predictive-rerouting]
updated: 2026-12-30
---

# Carvalho et al. 2026: PRESAGE, a barrier-function layer that reroutes the whole arm

Gabriel Peixoto de Carvalho, Fernanda Miyuki Yamada, Hiroki Takahashi, Tetsuya Sawanobori and Takato Horii (Osaka University, University of Electro-Communications, Connected Robotics). "PRESAGE: Predictive RErouting for Safe Action GEneration", arXiv 2612.14886 [cs.RO], v1 of 9 December 2026. A preprint; the code is announced for publication. [arXiv](https://arxiv.org/abs/2612.14886). Read in part: the main text and the supplement's augmentation experiment; the other supplementary sections the main text cites (S1.2, S6, S8) are not read, and no claim here rests on them.

## What it shows

- **The layer.** A safety layer for a frozen generative policy (diffusion, flow matching, or a vision-language-action policy). Robot links and the carried object are capsules, and every pair of a robot capsule and an obstacle capsule gets its own barrier, the signed distance minus a margin. The discrete-time condition lets a barrier fall by at most a fraction γ per control step (§4.1, §4.2). See [[control-barrier-functions]].
- **Three ways to apply it.** A filter at execution time: a model-predictive quadratic program over a horizon of control steps, with the obstacle predicted at constant velocity and each condition relaxed by a slack. Guidance at generation time: a repulsion term added while the policy samples its motion plan. Or both in sequence (§4.3 to §4.5).
- **A proposition with stated premises.** Proposition 1 says that, if every pair meets the condition exactly at every control step and starts safe, the clearance stays at or above the margin at the control steps; with a one-step error ε it stays above the margin minus ε/γ. It concerns the kept pairs of capsules and the commanded joint configurations, and the authors say it does not extend through the unmodelled robot controller to the real robot. Its error bound needs ε below γ times the margin; they derive no bound for their linearisation error, and the error has no bound when the fallback solver fails too (§4.3).
- **Pick and place, moving human arm.** Diffusion Policy with absolute joint targets, 156 episodes of the designed set: safe success (task done and no collision) 20.5 % for the frozen policy and 61.5 % with the filter, collisions 76.3 % and 0.0 %, task success 84.6 % and 61.5 %. On the designed set no other layer in the table passes 32.7 % safe success (on the stress set the AEGIS-style filter with Diffusion Policy reaches 36.1 %); the others are an AEGIS-style filter, SafeFlow, SafeDiffuser, OmniGuide, PACS and SafeFlowMatcher, each run with the generator it suits, by the authors (Table 7). On the stress set (static arm, 205 episodes) safe success rises from 16.6 to 47.8 %. With the other generators the filter's collision rate is 1.9 % or lower on the designed set (Table 7, §6).
- **Whole arm against end effector.** With the barrier on the end effector alone, 43.6 % of the 156 episodes collide; with the whole arm, 0.0 % (§1, Table 8). Removing the prediction left safe success at 62.8 % against 61.5 % on this task (Table 8); the authors report that prediction helps at 0.90 m/s in isolation tests (Table 5, summarised in Table 18, Q2).
- **Speed.** In the speed test of six designed motions, every episode stays clear up to 0.40 m/s, and up to 2.00 m/s collisions stay at or below 10.3 % (Table 11); in the isolation test the whole-arm filter collides in 0.4 % of episodes at 0.15 and 0.20 m/s and 1.3 % at 0.40 m/s. The proposition's no-contact-between-steps argument needs the surface speeds of robot and obstacle to sum to less than 1.6 m/s with the authors' parameters and a command that meets every exact condition; at 0.90 m/s with a second arm they find none exists in 198 of 199 collisions (§5.3).
- **VLA policies.** On SafeLIBERO with π0.5 (1,527 of 1,600 episodes), the frozen policy has a collision avoidance rate of 20.8 %, task success of 49.8 % and 68.2 % collisions. The obstacles are static and, as the authors describe it, come from camera perception. The filter at its default margin reaches 94.0 %, 30.6 % and 2.0 %; with a 1 mm margin 79.3 %, 52.7 % and 13.5 %. The 1 mm cap was set after a test on 320 episodes of the same benchmark that, the authors say, does not isolate its effect. The authors' reproduction of AEGIS gives 79.6 %, 55.5 % and 15.3 %, against 77.9 % and 68.1 % reported by AEGIS's authors on their own episodes, so it is not a head-to-head (Table 14). On LIBERO-Safety with a fine-tuned π0.5, 2,372 benchmark episodes: collisions fall from 33.3 to 1.7 %, safe success stays at 12.6 and 12.0 %. In two scenes the authors added with a moving hand, safe success rises from 15.0 to 73.0 % (Table 15).
- **Perception.** With simulated depth perception in place of the exact pose, collisions reach 3.2 % (designed) and 14.1 % (stress) on the sparse grid, 2.6 and 3.9 % on the dense one, and safe success drops by 3.9 to 15.4 points. Every collision observed coincides with capsules that do not enclose the arm (Table 16, §5.6). The simulated pipeline separates the arm from the scene perfectly (§5.4).
- **A real robot.** A six-joint Realman RM65-BI, an overhead depth camera and a hand model pushed at the arm on a rod, nine runs (three holding a pose, six reaching between two targets). The obstacle was tracked in 38.5 to 86.8 % of control steps (Table 17), although §2 says the method needs sensors that see the obstacle at every step. The loop runs at 20 Hz; the filter's median solve takes 6.3 to 6.7 ms, the diffusion planner 58 to 60 ms, run in a control step once every five steps. In the reach runs 20.5 to 21.3 % of control steps took longer than the 50 ms period, and the following steps ran shorter so the mean period stayed at 49.9 ms (Table 17, §5.4.2). The authors call it a proof of concept; the runs report no collision counts.

## How

Simulation of four arms, two manipulation tasks and three generator families, with moving obstacles authored or randomised by the authors, and two benchmark suites for VLA policies. The authors run the baselines with their own generators and reproduce AEGIS themselves. The real-robot part has nine runs and reports timing, not collision counts.

## Limits

The authors say:

- The obstacle's pose is treated as exact in the proofs, its motion as constant velocity, and the robot as executing each command within one control step. In simulation the robot completes a median of 55 % of each commanded step, and at 14 of 18 first contacts examined the filter had used zero slack, so joint-controller lag may explain them; the experiment does not isolate it (§3, §5.6).
- Slack lets the program always have a solution while the robot is inside its joint limits, but not one that meets the exact conditions. When the fallback solver fails too, the filter sends its previous command again without checking it (§4.3).
- The filter reaches its limits on the links nearest the base, with obstacles faster than 0.40 m/s (collisions grow) and with several obstacles arriving together, where no command may meet every condition; at 0.90 m/s collisions remain even at the robot's velocity limits (Table 18, Q6).
- Safety costs task success: 27.3 and 40.2 % of the tasks the frozen Diffusion Policy completes (Table 18, Q4). The policy and the filter do not inform each other; the filter can only change motion close to what the policy proposes (§5.6).
- Guidance is sensitive to its scale and does not carry Proposition 1 (§4.4, §5.6).
- They claim no compliance with ISO/TS 15066 and treat a person as a geometric obstacle (§3).

A careful reader adds:

- The comparisons come from one group, in simulation, with obstacle motions the authors designed or selected. The authors note that the stress set was picked by a screen that used the filter, so it "may favor the filter"; on a control set of 72 static scenes chosen without it, though it includes the 22 stress poses (587 episodes), the filter reaches 24.2 % safe success against 8.3 % for the frozen Diffusion Policy (§5.3), far below the 47.8 % of the stress set.
- The headline "no collision" is for the exact obstacle pose; with simulated perception collisions return, and the real-robot runs report none of them.
- The supplement's augmentation experiment gives the AEGIS-style filter the authors' own geometry, prediction, horizon, slack, culling and velocity limit: it then reaches 0.6 to 5.1 points more safe success than their filter in three of four cells, with Diffusion Policy on the stress set 7.8 points behind, and it collides in one to three episodes per set where their filter collides in none (Table S2). Much of the headline gap to AEGIS is therefore the added components, not the barrier approach.
- On the LIBERO-Safety benchmark scenes the filter did not raise safe success (12.6 to 12.0 %).

## Against the wiki

- [[2025-hu-vlsa-vision-language]]: **extends** and partly **confirms**. A reproduction of AEGIS reaches a similar collision avoidance rate (79.6 against 77.9 %) but a lower task success (55.5 against 68.1 %) (Table 14). The comparison table lists AEGIS as guarding the end effector only, with no obstacle-motion model; the 77.9 % is AEGIS's own figure on its own episodes.
- [[2026-park-your-model-already]]: **touches**. The table lists KNOWS as without a guarantee and not covering the whole arm, and §1 says it constrains the end effector alone.
- [[2026-agarwal-multi-link-safety]]: **extends**. That paper guards wrist and forearm against a moving hazard; this one puts a barrier on every link and the carried object. The related-work section of this source does not mention it.
- [[2026-tsinghua-libero-safety-comprehensive]]: **extends**. This source cites a benchmark called LIBERO-Safety (Cui et al., 2026), which we take to be this one, and runs it with a fine-tuned π0.5 and a whole-arm filter that solves at every control step.
- [[control-barrier-functions]]: **extends**; page updated.
- [[action-chunking]]: **touches**. The filter rebuilds its reference at every control step from the current chunk's increments, and the authors name continuing the next chunk from what the filter executed, as real-time chunking does, as open (§6).

## For zOS

[[safety-path]]: no change of state. Our reading: it is another filter on the commanded motion, with a more explicit statement of its premises than earlier ones, and the premises are the open points: an exact obstacle pose that encloses the true obstacle, constant-velocity motion over a step, a controller that follows within one step, a floating-point optimiser with an unchecked last resort. None of it is proved in a prover; Proposition 1 is a paper proof. The layer reads the joint configuration from the controller independently of the policy's observation (§3), which is in line with the rule that the loop owns its sensors; the text read does not say where the obstacle estimate comes from beyond motion capture or depth cameras as examples. [[real-time-loops]]: the real-robot timing shows the filter's solve is small beside the planner, and that in the reach runs about a fifth of control steps ran over the 50 ms period, with a 95th percentile of 92 to 94 ms (Table 17); the hold runs without a planner also overran in 2.8 to 13 % of steps. Our reading: the text gives no worst case, so no bound on the loop is shown.
