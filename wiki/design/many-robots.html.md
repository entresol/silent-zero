# Many robots

> Swarms and robot cells as scenarios on top of Silent Zero: what the base brings (leases, time budgets, isolated network stack, the robot’s own last word), what has to be built on top (leases between machines, a time-bounded network, agreement under a deadline); nothing built.

Design · LLM reviewed · updated 2026-12-25 · 13 sources · https://silentzero.ooo/wiki/design/many-robots.html

Silent Zero starts with one robot doing one task. Robots that work together are likely to follow: a swarm of drones that decides as a group, or a cell on a factory floor where robots from manufacturing, logistics and storage hand work to each other. This page treats them as scenarios built on top of Silent Zero, like any other application, as the paper does since version 2026-12-25-v0.20 (Section 4, "From one robot to many"). They do not change the base or its claim. The page says what the base already brings to such scenarios, what has to be built on top, and what is open. Nothing on it is built or tested.

## What such a scenario needs

- **Rights between robots.** One robot must be able to give another a narrow right for a short time: to enter a zone, to take a part from its gripper. The right must be revocable, and a robot must be able to refuse a peer.
- **A hostile or broken peer must stay contained.** A peer may be faulty, hijacked or lying, the Byzantine case of [Byzantine faults](https://silentzero.ooo/wiki/concepts/byzantine-faults.html.md), one level up from the agent.
- **Each robot keeps the last word over its own motion.** No peer, no centre and no agreement among the swarm moves a motor past that robot's safety loop.
- **A time bound across machines,** when a motion depends on another robot. Stankovic's end-to-end deadlines over chains of distributed tasks name teams of robots as an application ([misconceptions about real-time computing](https://silentzero.ooo/wiki/sources/1988-stankovic-misconceptions-real-time.html.md), p. 14).

## What the base brings

| Need | What Silent Zero has | State | Source |
| --- | --- | --- | --- |
| Rights between robots | The broker's leases: attenuated, time-limited, revocable; IntentCap shows single-use leases in a prototype on a conventional host | designed; nothing proven for the broker | [The broker](https://silentzero.ooo/wiki/design/broker.html.md), [agent capabilities should follow task intent (IntentCap)](https://silentzero.ooo/wiki/sources/2026-zheng-llm-agent-capabilities.html.md) |
| Peer traffic cannot starve the loop | Processor time as a capability with a budget; a passive server runs on its client's budget, so a component serving peers is charged to them | implemented in seL4 MCS; MCS functional correctness proven on RISC-V, no theorem on temporal isolation | [MCS safety, an OS perspective](https://silentzero.ooo/wiki/sources/2026-heiser-mcs-safety-os.html.md), [Mixed criticality](https://silentzero.ooo/wiki/concepts/mixed-criticality.html.md), [The kernel](https://silentzero.ooo/wiki/design/kernel.html.md) |
| A compromised network stack stays outside the trusted base | Network driver and stack in their own protection domains, reached over channels | implemented in Microkit and LionsOS | [seL4 Microkit: User Manual, v2.3.0](https://silentzero.ooo/wiki/sources/nd-sel4-microkit-user-manual.html.md), [Drivers](https://silentzero.ooo/wiki/design/drivers.html.md), [LionsOS](https://silentzero.ooo/wiki/systems/lionsos.html.md) |
| Short path inside the robot | Round-trip IPC of 986 cycles on Intel Skylake, from Mi et al. 2019 as cited in a 2026 talk | measured | [MCS safety, an OS perspective](https://silentzero.ooo/wiki/sources/2026-heiser-mcs-safety-os.html.md), [seL4](https://silentzero.ooo/wiki/systems/sel4.html.md) |
| Fixed roles in a cell | One static description of components and channels, checked when the image is built | implemented in Microkit | [The static system](https://silentzero.ooo/wiki/design/static-system.html.md) |
| The robot's own last word | The safety loop runs at the highest criticality and has the final say over motion | designed; Simplex tested elsewhere, not on Silent Zero | [The safety path](https://silentzero.ooo/wiki/design/safety-path.html.md) |

Our reading: the weight lies in the first three rows. Fast IPC keeps the path from the network driver through coordination and broker to the loop short while each step stays isolated. It does not make the network between robots faster.

## What the sources show from outside

- **Industry grants rights of way already, from one centre.** In VDA 5050 3.0.1 a robot asks before it enters a zone that needs release; the fleet control grants, queues, rejects or revokes, optionally with a `leaseExpiry`, and without an answer the robot does not enter ([VDA 5050 version 3.0.1, the interface between mobile robots and a fleet control](https://silentzero.ooo/wiki/sources/2026-vda-interface-communication-mobile.html.md), §6.4.3, §6.9). The robot cannot verify from the message itself who sent an instant action (§6.2.3.3). In version 2.1.0 the vehicle only reports its emergency stop and protective-field violations to the master control ([VDA 5050 version 2.1.0, the interface between AGVs and a master control](https://silentzero.ooo/wiki/sources/2025-vda-interface-communication-automated.html.md), §6.10.6). Our reading: the protocol has the shape of a lease, leaves the safety function on the vehicle, and puts all other authority in one centre.
- **Coordination between vendors rests on a shared schedule and a judge.** Open-RMF's fleet managers report their robots' intended trajectories to one database and negotiate conflicts, and a judge chosen by the integrator decides; no adversary is considered ([Open Robotics (undated): RMF Core Overview, in "Programming Multiple Robots with ROS 2"](https://silentzero.ooo/wiki/sources/nd-osrf-rmf-core-overview.html.md)).
- **Swarms without a centre can contain liars, slowly.** Blockchain-based agreement kept the error low with up to 9 Byzantine robots of 24 on real robots, at the cost of delay; the authors advise keeping time-critical processing off the chain ([Robot swarms neutralize harmful Byzantine robots using a blockchain-based token economy](https://silentzero.ooo/wiki/sources/2023-strobel-robot-swarms-neutralize.html.md); [Blockchain technology secures robot swarms](https://silentzero.ooo/wiki/sources/2020-strobel-blockchain-technology-secures.html.md), §7.2).
- **An seL4-based fleet layer exists, with a centre.** Cohesix gives a Queen the orchestration authority over narrow Worker roles ([Cohesix](https://silentzero.ooo/wiki/systems/cohesix.html.md)).

## What has to be built on top, and is open

- **A protocol for leases between machines.** A lease today is a kernel capability inside one machine. Between robots it needs a message that the receiver can check and the issuer can revoke. Who stands behind a peer's grant, a person, an operator or the cell's configuration, is open.
- **Network drivers with a time bound, and a shared clock.** A wired cell can get delays with sub-microsecond jitter from [Time-Sensitive Networking (TSN)](https://silentzero.ooo/wiki/concepts/time-sensitive-networking.html.md); in a 2018 measurement the time-aware shaper kept the spread at or below 0.56 µs over up to two hops, an observation from which the paper derives no bound ([Time-Sensitive Networking for robotics](https://silentzero.ooo/wiki/sources/2018-gutierrez-time-sensitive-networking.html.md), Tables II and III). Over 5G a 2026 study observed a maximum of 18.41 ms for one flow, over 23 ms with several, and could give only a percentile as its "upper bound" ([5G latency and jitter against time-aware schedules](https://silentzero.ooo/wiki/sources/2026-rodriguez-martin-impact-5g-latency.html.md), §VI). No source here shows TSN on seL4. Our reading: a guarantee between robots is never stronger than the network beneath it, and over radio it is at best probabilistic.
- **Agreement under a deadline.** Byzantine agreement needs more than two-thirds loyal parties with oral messages, or signatures ([Lamport, Shostak and Pease: The Byzantine Generals Problem (1982)](https://silentzero.ooo/wiki/sources/1982-lamport-byzantine-generals-problem.html.md), §2–§5). Reaching it within the deadline of a motion is research, not composition of existing parts; neither swarm paper attempts it.
- **Timers.** Microkit provides no timers or sleep API, so periodic coordination needs a timer driver of its own, as the loop does ([seL4 Microkit: User Manual, v2.3.0](https://silentzero.ooo/wiki/sources/nd-sel4-microkit-user-manual.html.md), [Real-time loops](https://silentzero.ooo/wiki/design/real-time-loops.html.md)).

## Related

[Multi-robot coordination](https://silentzero.ooo/wiki/concepts/multi-robot-coordination.html.md), [Time-Sensitive Networking (TSN)](https://silentzero.ooo/wiki/concepts/time-sensitive-networking.html.md), [Real time](https://silentzero.ooo/wiki/concepts/real-time.html.md), [The broker](https://silentzero.ooo/wiki/design/broker.html.md), [The safety path](https://silentzero.ooo/wiki/design/safety-path.html.md), [Byzantine faults](https://silentzero.ooo/wiki/concepts/byzantine-faults.html.md).

## Open

- Whether a peer lease is issued by each robot's own broker, or by a broker for the cell, and how revocation reaches a robot that is out of range.
- What a robot does when a peer's grant expires in the middle of a joint motion: VDA 5050 stops by default with a critical error when a release is lost ([VDA 5050 version 3.0.1, the interface between mobile robots and a fleet control](https://silentzero.ooo/wiki/sources/2026-vda-interface-communication-mobile.html.md), §6.9). The same rule is a candidate for Silent Zero.
- How the weapons declaration in Section 6 of the paper applies to swarms. Since version 2026-12-25-v0.20 the paragraph says that it holds for robots that coordinate, on a factory floor or in a swarm of drones; what that means for the reference design is not stated.

## Sources

- [5G latency and jitter against time-aware schedules](https://silentzero.ooo/wiki/sources/2026-rodriguez-martin-impact-5g-latency.html.md)
- [agent capabilities should follow task intent (IntentCap)](https://silentzero.ooo/wiki/sources/2026-zheng-llm-agent-capabilities.html.md)
- [Blockchain technology secures robot swarms](https://silentzero.ooo/wiki/sources/2020-strobel-blockchain-technology-secures.html.md)
- [Cohesix, a research operating system for edge AI](https://silentzero.ooo/wiki/sources/2026-bower-cohesix-research-operating.html.md)
- [Lamport, Shostak and Pease: The Byzantine Generals Problem (1982)](https://silentzero.ooo/wiki/sources/1982-lamport-byzantine-generals-problem.html.md)
- [MCS safety, an OS perspective](https://silentzero.ooo/wiki/sources/2026-heiser-mcs-safety-os.html.md)
- [misconceptions about real-time computing](https://silentzero.ooo/wiki/sources/1988-stankovic-misconceptions-real-time.html.md)
- [Open Robotics (undated): RMF Core Overview, in "Programming Multiple Robots with ROS 2"](https://silentzero.ooo/wiki/sources/nd-osrf-rmf-core-overview.html.md)
- [Robot swarms neutralize harmful Byzantine robots using a blockchain-based token economy](https://silentzero.ooo/wiki/sources/2023-strobel-robot-swarms-neutralize.html.md)
- [seL4 Microkit: User Manual, v2.3.0](https://silentzero.ooo/wiki/sources/nd-sel4-microkit-user-manual.html.md)
- [Time-Sensitive Networking for robotics](https://silentzero.ooo/wiki/sources/2018-gutierrez-time-sensitive-networking.html.md)
- [VDA 5050 version 2.1.0, the interface between AGVs and a master control](https://silentzero.ooo/wiki/sources/2025-vda-interface-communication-automated.html.md)
- [VDA 5050 version 3.0.1, the interface between mobile robots and a fleet control](https://silentzero.ooo/wiki/sources/2026-vda-interface-communication-mobile.html.md)

## Related pages

- [Drivers](https://silentzero.ooo/wiki/design/drivers.html.md)
- [Real-time loops](https://silentzero.ooo/wiki/design/real-time-loops.html.md)
- [The broker](https://silentzero.ooo/wiki/design/broker.html.md)
- [The kernel](https://silentzero.ooo/wiki/design/kernel.html.md)
- [The safety path](https://silentzero.ooo/wiki/design/safety-path.html.md)
- [The static system](https://silentzero.ooo/wiki/design/static-system.html.md)
- [Byzantine faults](https://silentzero.ooo/wiki/concepts/byzantine-faults.html.md)
- [Mixed criticality](https://silentzero.ooo/wiki/concepts/mixed-criticality.html.md)
- [Multi-robot coordination](https://silentzero.ooo/wiki/concepts/multi-robot-coordination.html.md)
- [Real time](https://silentzero.ooo/wiki/concepts/real-time.html.md)
- [Time-Sensitive Networking (TSN)](https://silentzero.ooo/wiki/concepts/time-sensitive-networking.html.md)
- [Cohesix](https://silentzero.ooo/wiki/systems/cohesix.html.md)
- [LionsOS](https://silentzero.ooo/wiki/systems/lionsos.html.md)
- [seL4](https://silentzero.ooo/wiki/systems/sel4.html.md)
- [First CHERIoT silicon](https://silentzero.ooo/wiki/sources/2026-chisnall-first-cheriot-silicon.html.md)
- [IEEE 802.1: the Time-Sensitive Networking Task Group](https://silentzero.ooo/wiki/sources/nd-ieee-time-sensitive-networking.html.md)
- [Traffic Management Interfaces for the Next Generation (Open-RMF)](https://silentzero.ooo/wiki/sources/2025-grey-traffic-management-interfaces.html.md)
