# WM4VLA, a world model that forecasts what the robot will see

> WM4VLA: a world model forecasts the camera image for the next chunk’s start; 31 of 50 moving-ball trials against 26 for RTC on one arm. measurement, partly read, reviewed.

Source · Ji et al. 2026 · LLM reviewed · updated 2026-12-27 · https://silentzero.ooo/wiki/sources/2026-ji-real-time-vlas.html

Kangye Ji, Lei Bai, Huanan Liu, Ye Li, Hanyun Cui, Liuyang Song, Chenglei Wu, Hongbo Zhang, Yuan Meng and Zhi Wang (Tsinghua University, Velabot AI, Peking University). "Real-Time VLAs with World Model Foresight", arXiv 2612.17132v2 [cs.RO], 11 December 2026. A preprint. [arXiv](https://arxiv.org/abs/2612.17132). Read: the abstract, the introduction, the experiments (§5), the limitations (§6) and the appendix on real-world set-up and latency (Table 17). Not read in detail: the method section, the related work and the other appendices. No claim on this page rests on the unread parts.

## What it shows

- **The problem.** Asynchronous action chunking runs the model while the robot executes the previous chunk. The new chunk is then planned from a camera image that is already old when the chunk starts to run. The authors call this observation–execution misalignment (abstract, Figure 1).
- **The method.** While the robot executes committed actions, a world model forecasts the camera images expected at the time the next chunk will start, and the policy plans that chunk from the forecast. The world model is conditioned on the forecast horizon and predicts the future image directly, without intermediate frames. Because forecasting runs before the policy call, every millisecond of world-model latency lengthens the horizon to be forecast (abstract).
- **World-model speed.** A stack of changes cut the image-to-image latency from 4178.7 ms to 31.3 ms on one NVIDIA RTX 4090, a factor of 133.5 (§5.4, Table 4). The 4.18 s figure in the abstract is the world model's, not the policy's. The authors say 31.3 ms stays below half of the 64 ms policy latency of the set-up (§5.4).
- **Effect of the forecast.** On Meta-World, averaged over delays of one to four steps, macro success was 47.56 per cent with stale images, 55.91 with forecasts and 60.53 with true future images (§5.3). On Kinetix the policy delay was eight steps and the world-model delay one to four steps, averaged. The solve rate was 12.05 per cent with stale states, 66.80 with forecasts and 87.59 with true future states (§5.3).
- **Real robot.** A Franka Research 3 picked a moving tennis ball off a conveyor and placed it in a bowl, 50 trials per method: synchronous 23 of 50 (46 per cent), naive asynchronous 20 (40), RTC 26 (52), WM4VLA 31 (62) (§5.2, Table 3). The policy was a π0.5 checkpoint adapted on 200 teleoperated demonstrations; the controller ran at 20 Hz with a chunk of 50 actions (appendix).
- **Deadlines.** The controller deadline was 50 ms. Synchronous execution missed 27.24 per cent of the 20 Hz slots while it waited for the next chunk. Naive asynchronous, RTC and WM4VLA missed none (appendix, Table 17). End-to-end latency from observation to first action averaged 144.71 ms for WM4VLA, 106.08 for naive asynchronous, 341.18 for RTC and 109.33 for synchronous (Table 17).

## How

WM4VLA leaves the policy's architecture alone and adds a distilled world model, post-trained from a public video model (Cosmos-Predict2.5-2B) on the authors' demonstrations. The simulations use Kinetix (12 environments) and Meta-World MT50; the real robot ran the policy and world model serially on a GPU. In simulation the baselines are naive asynchronous execution, RTC, training-time RTC, VLASH and REMAC, with and without adapting the policy to the forecasts (§5.1, tables 1 and 2); synchronous execution is compared only on the real robot (Table 3).

## Limits

The authors name the following (§6).

- The world model beside the policy needs more GPU memory. This may complicate deployment on resource-constrained edge devices, and the authors say compression or memory-efficient co-deployment could help.
- Conditioning on a single frame gives no explicit velocity for independently moving objects, and longer forecast horizons accumulate error.

A careful reader adds the following (inference).

- The real-robot result rests on one task, one robot and 50 trials per method. The paper reports no interval, and RTC at 52 per cent against WM4VLA at 62 per cent is a small gap against sampling noise.
- The deadline figures are observed timings of one set-up. No bound on the delay is given, and nothing says what happens if the forecast is wrong.
- The forecast is a learned prediction. It narrows staleness; it does not prove that the next chunk fits the scene.
- Adding a second large model to the loop adds 31.3 ms and a failure source to the learned side, which the loop below it still has to survive.

## Against the wiki

- [Action chunking](https://silentzero.ooo/wiki/concepts/action-chunking.html.md): **extends**. The page lists inference-side and training-side answers to stale inputs; this is a third kind, a forecast of the future image, close to FutureRTC ([FutureRTC](https://silentzero.ooo/wiki/sources/2026-jiang-futurertc-real-time.html.md)), which predicts observation and state with an adapter. Neither bounds the delay.
- [Real-Time Execution of Action Chunking Flow Policies](https://silentzero.ooo/wiki/sources/2025-black-real-time-execution.html.md): **extends**, no conflict. RTC is a baseline here. On the authors' real task it scores higher than synchronous and naive asynchronous execution (26 of 50 against 23 and 20) and lower than WM4VLA. Our reading: with these counts the gaps are small.
- [Real-time loops](https://silentzero.ooo/wiki/design/real-time-loops.html.md): **extends**. The paper gives observed timings and a count of missed 20 Hz slots for four execution schemes on one arm.
- [FASTER, reaction time of flow VLAs](https://silentzero.ooo/wiki/sources/2026-lu-faster-rethinking-real.html.md): related. FASTER shortens the time to the first action; this source shortens the staleness of what the chunk was planned from. Our reading: the two address different parts of the delay.

## For Silent Zero

[Real-time loops](https://silentzero.ooo/wiki/design/real-time-loops.html.md): no change of state. Our reading: it is one more learned part on the slow side of the loop, with measured timings on one research arm and no bound. The loops below it still execute on time or fall back. [The safety path](https://silentzero.ooo/wiki/design/safety-path.html.md): no change; the paper makes no safety claim.

## Related pages

- [Real-time loops](https://silentzero.ooo/wiki/design/real-time-loops.html.md)
- [The safety path](https://silentzero.ooo/wiki/design/safety-path.html.md)
- [Action chunking](https://silentzero.ooo/wiki/concepts/action-chunking.html.md)
- [FASTER, reaction time of flow VLAs](https://silentzero.ooo/wiki/sources/2026-lu-faster-rethinking-real.html.md)
- [FutureRTC](https://silentzero.ooo/wiki/sources/2026-jiang-futurertc-real-time.html.md)
- [Real-Time Execution of Action Chunking Flow Policies](https://silentzero.ooo/wiki/sources/2025-black-real-time-execution.html.md)
