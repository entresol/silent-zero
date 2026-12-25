---
type: concept
status: reviewed
sources: [2025-vda-interface-communication-automated, 2026-vda-interface-communication-mobile, nd-osrf-rmf-core-overview, 2025-grey-traffic-management-interfaces, 2020-strobel-blockchain-technology-secures, 2023-strobel-robot-swarms-neutralize, 1982-lamport-byzantine-generals-problem, 2026-bower-cohesix-research-operating]
short: Many robots sharing space, tasks and right of way
updated: 2026-12-25
---

# Multi-robot coordination

How several robots share a space, divide tasks and settle who may go where. Two kinds recur in the sources. Industrial fleets of different vendors share a building, coordinated by a fleet control. Swarms are many similar robots that reach decisions among themselves, without a centre. Between these two lie designs that spread the work across several managers but keep one shared record or one judge.

## State, December 2026

- **Industry coordinates from a centre.** VDA 5050, the interface recommendation of the German automotive and machinery associations, connects automated guided vehicles to a central master control. In version 2.1.0 the master control "provides orders and coordinates the AGVs traffic", and the document says that autonomous systems are "not completely decentralized (swarm intelligence)" ([[2025-vda-interface-communication-automated]], §3). The current version, 3.0.1 of 2 December 2026, keeps "a centralized fleet control system" (§1). It drops the sentence on swarms without saying why. It also takes safety, traffic-management logic and cybersecurity out of its scope (§2) ([[2026-vda-interface-communication-mobile]]).
- **Zones are leased.** In VDA 5050 3.0.1 a robot asks before it enters a zone that needs release, and the fleet control answers granted, queued, rejected or revoked, optionally with a `leaseExpiry`. Without an answer in time the robot does not enter. A release lost inside the zone leads by default to a stop with a critical error ([[2026-vda-interface-communication-mobile]], §6.4.3, §6.9). Our reading: the protocol already uses a time-limited, revocable grant of a right of way, issued by one centre.
- **Several fleets share one schedule.** In Open-RMF, every fleet manager reports the intended trajectories of its robots to "a centralized database". When a conflict is coming, the fleet managers negotiate and "a third-party judge (deployed by the system integrator)" chooses ([[nd-osrf-rmf-core-overview]]). The robots themselves do not negotiate. A 2025 proposal for the next generation says Open-RMF "does not want to be limited to a single centralized dispatching architecture"; it still keeps a central server that checks destinations for conflicts ([[2025-grey-traffic-management-interfaces]]).
- **Swarms can outvote liars, under conditions.** Two papers from one group give a swarm a blockchain so that it can reach agreement with Byzantine robots in it (see [[byzantine-faults]]). In simulation with 20 robots, one Byzantine robot already harmed a classical linear consensus protocol (median harm above 10 per cent). The blockchain approach was "largely unaffected" with up to seven ([[2020-strobel-blockchain-technology-secures]], §6.2.1). On up to 24 real robots, with 9 of them Byzantine, a token economy kept the median error below 2.2 per cent ([[2023-strobel-robot-swarms-neutralize]], Experiment 1a). Both advise keeping fast or time-critical processing off the chain (2020, §7.2; 2023, Discussion). The 2023 swarm is closed. Its size is fixed and a host creates the first block before each run.

## What the sources say about the trade-off

In our reading, a centre is simple to reason about and is a single point of failure, of trust and of delay. VDA 5050's robots, when the connection drops, finish what has been released and stop, or carry on if they navigate freely ([[2025-vda-interface-communication-automated]], §6.2, §8.1). The Open-RMF chapter assumes that every fleet reports honestly and discusses no adversary ([[nd-osrf-rmf-core-overview]]). Its proposal warns that pausing and resuming robots over a network with latency can lead to physical deadlock, and recommends telling a robot how far it may travel ([[2025-grey-traffic-management-interfaces]]). The swarm papers avoid the centre and pay in delay. Blocks take time, and the authors advise against blockchains where fast reactions are needed ([[2020-strobel-blockchain-technology-secures]], §7.2).

Our reading: no source in the wiki coordinates robots of different owners among themselves, without a centre, under a time bound, against a hostile participant.

## In zOS

zOS starts with one robot and one task. Coordination of many robots is a scenario built on top of it, like any other application, and it does not change the base. What the base brings to such a scenario, and what it does not, is on [[many-robots]]. Two observations from the sources bear on it.

- The grant that VDA 5050 issues for a zone has the shape of a zOS lease: narrow, limited in time and revocable ([[broker]]). Our reading: the difference is where the grant comes from and who checks it. In VDA 5050 the centre decides and the robot obeys a sender it cannot verify by the message alone ([[2026-vda-interface-communication-mobile]], §6.2.3.3).
- In VDA 5050 2.1.0 the vehicle only reports its emergency stop and protective-field violations to the master control ([[2025-vda-interface-communication-automated]], §6.10.6), and the swarm papers advise keeping time-critical processing off the chain. Our reading: the sources keep the robot's own protection local, as zOS does with the loop's last word ([[safety-path]]).

## Related

[[byzantine-faults]], [[time-sensitive-networking]], [[cohesix]] (an seL4-based layer for edge fleets, with a central "Queen"), [[ros]], [[dds]], [[many-robots]].

## Open questions

- How a grant between two robots is rooted when no centre issues it: who stands behind it, and how the receiving robot checks it.
- Whether a swarm's agreement can be reached within a deadline that a motion needs. The two swarm papers do not try.
- Why VDA 5050 3.0 dropped its sentence on swarms and its fleet-size requirement; the document gives no reason.
