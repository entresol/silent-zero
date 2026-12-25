# Multi-robot coordination

> Many robots sharing space and tasks: VDA 5050’s central fleet control and its zone leases, Open-RMF’s shared schedule and judge, swarms that outvote Byzantine robots; no source coordinates robots of different owners without a centre under a time bound.

Concept · LLM reviewed · updated 2026-12-25 · 8 sources · https://silentzero.ooo/wiki/concepts/multi-robot-coordination.html

How several robots share a space, divide tasks and settle who may go where. Two kinds recur in the sources. Industrial fleets of different vendors share a building, coordinated by a fleet control. Swarms are many similar robots that reach decisions among themselves, without a centre. Between these two lie designs that spread the work across several managers but keep one shared record or one judge.

## State, December 2026

- **Industry coordinates from a centre.** VDA 5050, the interface recommendation of the German automotive and machinery associations, connects automated guided vehicles to a central master control. In version 2.1.0 the master control "provides orders and coordinates the AGVs traffic", and the document says that autonomous systems are "not completely decentralized (swarm intelligence)" ([VDA 5050 version 2.1.0, the interface between AGVs and a master control](https://silentzero.ooo/wiki/sources/2025-vda-interface-communication-automated.html.md), §3). The current version, 3.0.1 of 2 December 2026, keeps "a centralized fleet control system" (§1). It drops the sentence on swarms without saying why. It also takes safety, traffic-management logic and cybersecurity out of its scope (§2) ([VDA 5050 version 3.0.1, the interface between mobile robots and a fleet control](https://silentzero.ooo/wiki/sources/2026-vda-interface-communication-mobile.html.md)).
- **Zones are leased.** In VDA 5050 3.0.1 a robot asks before it enters a zone that needs release, and the fleet control answers granted, queued, rejected or revoked, optionally with a `leaseExpiry`. Without an answer in time the robot does not enter. A release lost inside the zone leads by default to a stop with a critical error ([VDA 5050 version 3.0.1, the interface between mobile robots and a fleet control](https://silentzero.ooo/wiki/sources/2026-vda-interface-communication-mobile.html.md), §6.4.3, §6.9). Our reading: the protocol already uses a time-limited, revocable grant of a right of way, issued by one centre.
- **Several fleets share one schedule.** In Open-RMF, every fleet manager reports the intended trajectories of its robots to "a centralized database". When a conflict is coming, the fleet managers negotiate and "a third-party judge (deployed by the system integrator)" chooses ([Open Robotics (undated): RMF Core Overview, in "Programming Multiple Robots with ROS 2"](https://silentzero.ooo/wiki/sources/nd-osrf-rmf-core-overview.html.md)). The robots themselves do not negotiate. A 2025 proposal for the next generation says Open-RMF "does not want to be limited to a single centralized dispatching architecture"; it still keeps a central server that checks destinations for conflicts ([Traffic Management Interfaces for the Next Generation (Open-RMF)](https://silentzero.ooo/wiki/sources/2025-grey-traffic-management-interfaces.html.md)).
- **Swarms can outvote liars, under conditions.** Two papers from one group give a swarm a blockchain so that it can reach agreement with Byzantine robots in it (see [Byzantine faults](https://silentzero.ooo/wiki/concepts/byzantine-faults.html.md)). In simulation with 20 robots, one Byzantine robot already harmed a classical linear consensus protocol (median harm above 10 per cent). The blockchain approach was "largely unaffected" with up to seven ([Blockchain technology secures robot swarms](https://silentzero.ooo/wiki/sources/2020-strobel-blockchain-technology-secures.html.md), §6.2.1). On up to 24 real robots, with 9 of them Byzantine, a token economy kept the median error below 2.2 per cent ([Robot swarms neutralize harmful Byzantine robots using a blockchain-based token economy](https://silentzero.ooo/wiki/sources/2023-strobel-robot-swarms-neutralize.html.md), Experiment 1a). Both advise keeping fast or time-critical processing off the chain (2020, §7.2; 2023, Discussion). The 2023 swarm is closed. Its size is fixed and a host creates the first block before each run.

## What the sources say about the trade-off

In our reading, a centre is simple to reason about and is a single point of failure, of trust and of delay. VDA 5050's robots, when the connection drops, finish what has been released and stop, or carry on if they navigate freely ([VDA 5050 version 2.1.0, the interface between AGVs and a master control](https://silentzero.ooo/wiki/sources/2025-vda-interface-communication-automated.html.md), §6.2, §8.1). The Open-RMF chapter assumes that every fleet reports honestly and discusses no adversary ([Open Robotics (undated): RMF Core Overview, in "Programming Multiple Robots with ROS 2"](https://silentzero.ooo/wiki/sources/nd-osrf-rmf-core-overview.html.md)). Its proposal warns that pausing and resuming robots over a network with latency can lead to physical deadlock, and recommends telling a robot how far it may travel ([Traffic Management Interfaces for the Next Generation (Open-RMF)](https://silentzero.ooo/wiki/sources/2025-grey-traffic-management-interfaces.html.md)). The swarm papers avoid the centre and pay in delay. Blocks take time, and the authors advise against blockchains where fast reactions are needed ([Blockchain technology secures robot swarms](https://silentzero.ooo/wiki/sources/2020-strobel-blockchain-technology-secures.html.md), §7.2).

Our reading: no source in the wiki coordinates robots of different owners among themselves, without a centre, under a time bound, against a hostile participant.

## In Silent Zero

Silent Zero starts with one robot and one task. Coordination of many robots is a scenario built on top of it, like any other application, and it does not change the base. What the base brings to such a scenario, and what it does not, is on [Many robots](https://silentzero.ooo/wiki/design/many-robots.html.md). Two observations from the sources bear on it.

- The grant that VDA 5050 issues for a zone has the shape of a Silent Zero lease: narrow, limited in time and revocable ([The broker](https://silentzero.ooo/wiki/design/broker.html.md)). Our reading: the difference is where the grant comes from and who checks it. In VDA 5050 the centre decides and the robot obeys a sender it cannot verify by the message alone ([VDA 5050 version 3.0.1, the interface between mobile robots and a fleet control](https://silentzero.ooo/wiki/sources/2026-vda-interface-communication-mobile.html.md), §6.2.3.3).
- In VDA 5050 2.1.0 the vehicle only reports its emergency stop and protective-field violations to the master control ([VDA 5050 version 2.1.0, the interface between AGVs and a master control](https://silentzero.ooo/wiki/sources/2025-vda-interface-communication-automated.html.md), §6.10.6), and the swarm papers advise keeping time-critical processing off the chain. Our reading: the sources keep the robot's own protection local, as Silent Zero does with the loop's last word ([The safety path](https://silentzero.ooo/wiki/design/safety-path.html.md)).

## Related

[Byzantine faults](https://silentzero.ooo/wiki/concepts/byzantine-faults.html.md), [Time-Sensitive Networking (TSN)](https://silentzero.ooo/wiki/concepts/time-sensitive-networking.html.md), [Cohesix](https://silentzero.ooo/wiki/systems/cohesix.html.md) (an seL4-based layer for edge fleets, with a central "Queen"), [ROS and ROS 2](https://silentzero.ooo/wiki/systems/ros.html.md), [DDS](https://silentzero.ooo/wiki/systems/dds.html.md), [Many robots](https://silentzero.ooo/wiki/design/many-robots.html.md).

## Open questions

- How a grant between two robots is rooted when no centre issues it: who stands behind it, and how the receiving robot checks it.
- Whether a swarm's agreement can be reached within a deadline that a motion needs. The two swarm papers do not try.
- Why VDA 5050 3.0 dropped its sentence on swarms and its fleet-size requirement; the document gives no reason.

## Sources

- [Blockchain technology secures robot swarms](https://silentzero.ooo/wiki/sources/2020-strobel-blockchain-technology-secures.html.md)
- [Cohesix, a research operating system for edge AI](https://silentzero.ooo/wiki/sources/2026-bower-cohesix-research-operating.html.md)
- [Lamport, Shostak and Pease: The Byzantine Generals Problem (1982)](https://silentzero.ooo/wiki/sources/1982-lamport-byzantine-generals-problem.html.md)
- [Open Robotics (undated): RMF Core Overview, in "Programming Multiple Robots with ROS 2"](https://silentzero.ooo/wiki/sources/nd-osrf-rmf-core-overview.html.md)
- [Robot swarms neutralize harmful Byzantine robots using a blockchain-based token economy](https://silentzero.ooo/wiki/sources/2023-strobel-robot-swarms-neutralize.html.md)
- [Traffic Management Interfaces for the Next Generation (Open-RMF)](https://silentzero.ooo/wiki/sources/2025-grey-traffic-management-interfaces.html.md)
- [VDA 5050 version 2.1.0, the interface between AGVs and a master control](https://silentzero.ooo/wiki/sources/2025-vda-interface-communication-automated.html.md)
- [VDA 5050 version 3.0.1, the interface between mobile robots and a fleet control](https://silentzero.ooo/wiki/sources/2026-vda-interface-communication-mobile.html.md)

## Related pages

- [Many robots](https://silentzero.ooo/wiki/design/many-robots.html.md)
- [The broker](https://silentzero.ooo/wiki/design/broker.html.md)
- [The safety path](https://silentzero.ooo/wiki/design/safety-path.html.md)
- [Byzantine faults](https://silentzero.ooo/wiki/concepts/byzantine-faults.html.md)
- [Time-Sensitive Networking (TSN)](https://silentzero.ooo/wiki/concepts/time-sensitive-networking.html.md)
- [Cohesix](https://silentzero.ooo/wiki/systems/cohesix.html.md)
- [DDS](https://silentzero.ooo/wiki/systems/dds.html.md)
- [ROS and ROS 2](https://silentzero.ooo/wiki/systems/ros.html.md)
- [5G latency and jitter against time-aware schedules](https://silentzero.ooo/wiki/sources/2026-rodriguez-martin-impact-5g-latency.html.md)
- [Time-Sensitive Networking for robotics](https://silentzero.ooo/wiki/sources/2018-gutierrez-time-sensitive-networking.html.md)
