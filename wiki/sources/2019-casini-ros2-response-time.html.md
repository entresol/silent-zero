# response times of ROS 2 processing chains

> The ROS 2 executor as a non-preemptive scheduler with polling points and priority inversion; a response-time analysis under reservations, on move_base. proof, full text.

Source · Casini et al. 2019 · LLM reviewed · updated 2026-12-11 · https://silentzero.ooo/wiki/sources/2019-casini-ros2-response-time.html

Daniel Casini, Tobias Blaß, Ingo Lütkebohle and Björn B. Brandenburg (Scuola Superiore Sant'Anna, MPI-SWS, Bosch Corporate Research). "Response-Time Analysis of ROS 2 Processing Chains Under Reservation-Based Scheduling", ECRTS 2019, LIPIcs 133. Read: the authors' revised version with an erratum on Lemma 8, in full. Licence CC-BY; code at `boschresearch/ros2_response_time_analysis`.

## What it shows

- **ROS has its own scheduler.** ROS is "a middleware layer and not a proper operating system", yet its effect on timing is "rivaling or even exceeding that of the underlying OS", because it multiplexes message handlers onto shared threads with its own policy (§1).
- **How the ROS 2 executor schedules.** It runs callbacks to completion, so it is non-preemptive. It does not always consider all ready work: it caches a set of ready non-timer callbacks and refreshes it only at "polling points", when that set is empty; timers are not subject to these polling points. Messages that arrive in between wait for the next polling point, which causes priority inversion, and a callback can be blocked by several instances of a lower-priority one. Priority is fixed by callback type and registration order (§3). The authors built the model from the code and checked it with a special test node (§3).
- **An analysis.** A response-time analysis for chains of callbacks in ROS 2 "Crystal Clemmys" (December 2018), on top of a reservation scheduler such as Linux's `SCHED_DEADLINE`, built on Compositional Performance Analysis (§2, §5). An end-to-end bound per chain follows; analysing parts of chains together reduces pessimism (§5.4).
- **Evaluation.** Applied to a model of `move_base`, the core of the ROS navigation stack: the ROS 1 version, not yet ported, modelled as if it ran on ROS 2, with execution times from a Bosch-internal case study. Without the whole-chain analysis, interference is over-counted fourfold and the bound fails to converge at lower bandwidths (§6).

## How

Model from code inspection, validated against traces; proofs of the response-time bounds on paper; an evaluation on one navigation component. The proofs are mathematical arguments in the paper, not machine-checked.

## Limits

The authors say they "had to elide certain infrequently used aspects of ROS" and list the extensions left open, among them multi-threaded executors (§8). A careful reader adds:

- **One release, one executor.** The model is of ROS 2 Crystal and its single-threaded executor; later releases changed the executors, and the result does not carry over without checking.
- **Bounds assume the reservation.** The analysis is only as good as the OS's guarantee of budget per period; under a general-purpose kernel that guarantee is itself an assumption.

## Against the wiki

- [Real-time loops](https://silentzero.ooo/wiki/design/real-time-loops.html.md): extends it. A second scheduler above the kernel's, with polling points and priority inversion, is a reason to keep the motion loop out of ROS.
- [ROS and ROS 2](https://silentzero.ooo/wiki/systems/ros.html.md): the source for the executor's scheduling behaviour.

## For Silent Zero

Our reading: the paper shows that timing in a ROS 2 system depends on two schedulers, the kernel's and the executor's, and that bounding it took a dedicated analysis with stated assumptions. Silent Zero runs the loop that moves motors in its own protection domain, with a budget from the kernel, so a ROS 2 graph above it would not enter its timing. That supports the split of [Real-time loops](https://silentzero.ooo/wiki/design/real-time-loops.html.md) without changing its state: no bound for Silent Zero exists yet.

## Related pages

- [Real-time loops](https://silentzero.ooo/wiki/design/real-time-loops.html.md)
- [ROS and ROS 2](https://silentzero.ooo/wiki/systems/ros.html.md)
- [misconceptions about real-time computing](https://silentzero.ooo/wiki/sources/1988-stankovic-misconceptions-real-time.html.md)
