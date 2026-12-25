# Time-Sensitive Networking (TSN)

> Ethernet with bounded delay and a shared clock (802.1Qbv, 802.1AS): sub-microsecond spread measured over two hops; over 5G only a percentile.

Concept · LLM reviewed · updated 2026-12-25 · 3 sources · https://silentzero.ooo/wiki/concepts/time-sensitive-networking.html

A family of IEEE 802.1 standards that makes Ethernet deterministic: bounded latency, low variation of delay and low loss for the traffic that needs it, beside ordinary traffic on the same network ([IEEE 802.1: the Time-Sensitive Networking Task Group](https://silentzero.ooo/wiki/sources/nd-ieee-time-sensitive-networking.html.md)). Two of its parts are the ones the robot measurements in this wiki rely on. A time-aware shaper (802.1Qbv) opens and closes a gate per traffic class on a fixed schedule. A time service (802.1AS, a profile of IEEE 1588) gives every device the same clock, which such a schedule needs ([Time-Sensitive Networking for robotics](https://silentzero.ooo/wiki/sources/2018-gutierrez-time-sensitive-networking.html.md), §III-A).

## State, December 2026

- **Standards.** The IEEE 802.1 TSN task group grew out of Audio Video Bridging. Scheduled traffic (802.1Qbv-2015) and frame preemption (802.1Qbu-2016) are part of 802.1Q-2018. The time service 802.1AS dates from 2011 and was revised in 2020 and 2025, and a fault-tolerant timing amendment, 802.1ASed-2026, is listed. Profiles exist for vehicles (802.1DG-2025), aerospace (802.1DP-2025) and industrial automation (IEC/IEEE 60802). Wireless appears only as an ongoing project, P802.1Qee ([IEEE 802.1: the Time-Sensitive Networking Task Group](https://silentzero.ooo/wiki/sources/nd-ieee-time-sensitive-networking.html.md)).
- **For robots, measured on two hops.** A 2018 preprint compared ordinary, prioritised and scheduled traffic. With ordinary queues at 100 Mbit/s under 90 Mbit/s of load, the worst case reached 2,804 µs over one hop and 22,822 µs over two. With the time-aware shaper, the spread between fastest and slowest delivery stayed at or below 0.56 µs in every case ([Time-Sensitive Networking for robotics](https://silentzero.ooo/wiki/sources/2018-gutierrez-time-sensitive-networking.html.md), Tables II and III). The authors forecast that TSN will become the de facto standard for layers 1 and 2 in robotics, with middleware such as DDS and OPC UA on top (§V).
- **Over 5G the bound weakens.** A 2026 study put a 5G link into a TSN path. Wired, the worst delay was 40.53 µs. With 5G it was 18.41 ms, with 10.5 ms of jitter at the 99.9th percentile. A schedule stayed deterministic only with a window offset above about 15 ms, which the authors take from the 99.9th percentile of the 5G delay; the observed maximum lay above it ([5G latency and jitter against time-aware schedules](https://silentzero.ooo/wiki/sources/2026-rodriguez-martin-impact-5g-latency.html.md), §VI, §VI-A, §VI-B). The radio ran in a Faraday cage with one base station, downlink only, and no robot.

## In Silent Zero

Silent Zero runs on one machine first, and nothing in its first station needs a network with a time bound. Our reading: when robots coordinate a motion among themselves, the bound of that motion includes the network between them, so a guarantee between robots is never stronger than the network beneath it. In the measurements here, a scheduled wired path kept its spread below a microsecond over two hops; over 5G, the bound the study worked with was a percentile. See [Many robots](https://silentzero.ooo/wiki/design/many-robots.html.md) and [Real-time loops](https://silentzero.ooo/wiki/design/real-time-loops.html.md).

Whether seL4's driver framework supports TSN is not stated in any source in this wiki ([Drivers](https://silentzero.ooo/wiki/design/drivers.html.md)).

## Related

[DDS](https://silentzero.ooo/wiki/systems/dds.html.md), [ROS and ROS 2](https://silentzero.ooo/wiki/systems/ros.html.md), [Multi-robot coordination](https://silentzero.ooo/wiki/concepts/multi-robot-coordination.html.md), [Real-time loops](https://silentzero.ooo/wiki/design/real-time-loops.html.md).

## Open questions

- Which TSN-capable network controllers have user-mode drivers on seL4, and what a driver needs to keep the shaper's schedule and the clock.
- How a robot's control loop should behave when the shared clock fails; 802.1ASed-2026 addresses fault-tolerant timing, and its text has not been read here.

## Sources

- [5G latency and jitter against time-aware schedules](https://silentzero.ooo/wiki/sources/2026-rodriguez-martin-impact-5g-latency.html.md)
- [IEEE 802.1: the Time-Sensitive Networking Task Group](https://silentzero.ooo/wiki/sources/nd-ieee-time-sensitive-networking.html.md)
- [Time-Sensitive Networking for robotics](https://silentzero.ooo/wiki/sources/2018-gutierrez-time-sensitive-networking.html.md)

## Related pages

- [Drivers](https://silentzero.ooo/wiki/design/drivers.html.md)
- [Many robots](https://silentzero.ooo/wiki/design/many-robots.html.md)
- [Real-time loops](https://silentzero.ooo/wiki/design/real-time-loops.html.md)
- [Multi-robot coordination](https://silentzero.ooo/wiki/concepts/multi-robot-coordination.html.md)
- [Real time](https://silentzero.ooo/wiki/concepts/real-time.html.md)
- [DDS](https://silentzero.ooo/wiki/systems/dds.html.md)
- [ROS and ROS 2](https://silentzero.ooo/wiki/systems/ros.html.md)
