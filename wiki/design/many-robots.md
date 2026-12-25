---
type: design
status: reviewed
sources: [2026-heiser-mcs-safety-os, 1982-lamport-byzantine-generals-problem, 1988-stankovic-misconceptions-real-time, 2026-vda-interface-communication-mobile, 2025-vda-interface-communication-automated, nd-osrf-rmf-core-overview, 2020-strobel-blockchain-technology-secures, 2023-strobel-robot-swarms-neutralize, 2018-gutierrez-time-sensitive-networking, 2026-rodriguez-martin-impact-5g-latency, 2026-zheng-llm-agent-capabilities, nd-sel4-microkit-user-manual, 2026-bower-cohesix-research-operating]
short: What the base brings to swarms and robot cells
updated: 2026-12-25
---

# Many robots

zOS starts with one robot doing one task. Robots that work together are likely to follow: a swarm of drones that decides as a group, or a cell on a factory floor where robots from manufacturing, logistics and storage hand work to each other. This page treats them as scenarios built on top of zOS, like any other application, as the paper does since version 2026-12-25-v0.20 (Section 4, "From one robot to many"). They do not change the base or its claim. The page says what the base already brings to such scenarios, what has to be built on top, and what is open. Nothing on it is built or tested.

## What such a scenario needs

- **Rights between robots.** One robot must be able to give another a narrow right for a short time: to enter a zone, to take a part from its gripper. The right must be revocable, and a robot must be able to refuse a peer.
- **A hostile or broken peer must stay contained.** A peer may be faulty, hijacked or lying, the Byzantine case of [[byzantine-faults]], one level up from the agent.
- **Each robot keeps the last word over its own motion.** No peer, no centre and no agreement among the swarm moves a motor past that robot's safety loop.
- **A time bound across machines,** when a motion depends on another robot. Stankovic's end-to-end deadlines over chains of distributed tasks name teams of robots as an application ([[1988-stankovic-misconceptions-real-time]], p. 14).

## What the base brings

| Need | What zOS has | State | Source |
| --- | --- | --- | --- |
| Rights between robots | The broker's leases: attenuated, time-limited, revocable; IntentCap shows single-use leases in a prototype on a conventional host | designed; nothing proven for the broker | [[broker]], [[2026-zheng-llm-agent-capabilities]] |
| Peer traffic cannot starve the loop | Processor time as a capability with a budget; a passive server runs on its client's budget, so a component serving peers is charged to them | implemented in seL4 MCS; MCS functional correctness proven on RISC-V, no theorem on temporal isolation | [[2026-heiser-mcs-safety-os]], [[mixed-criticality]], [[kernel]] |
| A compromised network stack stays outside the trusted base | Network driver and stack in their own protection domains, reached over channels | implemented in Microkit and LionsOS | [[nd-sel4-microkit-user-manual]], [[drivers]], [[lionsos]] |
| Short path inside the robot | Round-trip IPC of 986 cycles on Intel Skylake, from Mi et al. 2019 as cited in a 2026 talk | measured | [[2026-heiser-mcs-safety-os]], [[sel4]] |
| Fixed roles in a cell | One static description of components and channels, checked when the image is built | implemented in Microkit | [[static-system]] |
| The robot's own last word | The safety loop runs at the highest criticality and has the final say over motion | designed; Simplex tested elsewhere, not on zOS | [[safety-path]] |

Our reading: the weight lies in the first three rows. Fast IPC keeps the path from the network driver through coordination and broker to the loop short while each step stays isolated. It does not make the network between robots faster.

## What the sources show from outside

- **Industry grants rights of way already, from one centre.** In VDA 5050 3.0.1 a robot asks before it enters a zone that needs release; the fleet control grants, queues, rejects or revokes, optionally with a `leaseExpiry`, and without an answer the robot does not enter ([[2026-vda-interface-communication-mobile]], §6.4.3, §6.9). The robot cannot verify from the message itself who sent an instant action (§6.2.3.3). In version 2.1.0 the vehicle only reports its emergency stop and protective-field violations to the master control ([[2025-vda-interface-communication-automated]], §6.10.6). Our reading: the protocol has the shape of a lease, leaves the safety function on the vehicle, and puts all other authority in one centre.
- **Coordination between vendors rests on a shared schedule and a judge.** Open-RMF's fleet managers report their robots' intended trajectories to one database and negotiate conflicts, and a judge chosen by the integrator decides; no adversary is considered ([[nd-osrf-rmf-core-overview]]).
- **Swarms without a centre can contain liars, slowly.** Blockchain-based agreement kept the error low with up to 9 Byzantine robots of 24 on real robots, at the cost of delay; the authors advise keeping time-critical processing off the chain ([[2023-strobel-robot-swarms-neutralize]]; [[2020-strobel-blockchain-technology-secures]], §7.2).
- **An seL4-based fleet layer exists, with a centre.** Cohesix gives a Queen the orchestration authority over narrow Worker roles ([[cohesix]]).

## What has to be built on top, and is open

- **A protocol for leases between machines.** A lease today is a kernel capability inside one machine. Between robots it needs a message that the receiver can check and the issuer can revoke. Who stands behind a peer's grant, a person, an operator or the cell's configuration, is open.
- **Network drivers with a time bound, and a shared clock.** A wired cell can get delays with sub-microsecond jitter from [[time-sensitive-networking]]; in a 2018 measurement the time-aware shaper kept the spread at or below 0.56 µs over up to two hops, an observation from which the paper derives no bound ([[2018-gutierrez-time-sensitive-networking]], Tables II and III). Over 5G a 2026 study observed a maximum of 18.41 ms for one flow, over 23 ms with several, and could give only a percentile as its "upper bound" ([[2026-rodriguez-martin-impact-5g-latency]], §VI). No source here shows TSN on seL4. Our reading: a guarantee between robots is never stronger than the network beneath it, and over radio it is at best probabilistic.
- **Agreement under a deadline.** Byzantine agreement needs more than two-thirds loyal parties with oral messages, or signatures ([[1982-lamport-byzantine-generals-problem]], §2–§5). Reaching it within the deadline of a motion is research, not composition of existing parts; neither swarm paper attempts it.
- **Timers.** Microkit provides no timers or sleep API, so periodic coordination needs a timer driver of its own, as the loop does ([[nd-sel4-microkit-user-manual]], [[real-time-loops]]).

## Related

[[multi-robot-coordination]], [[time-sensitive-networking]], [[real-time]], [[broker]], [[safety-path]], [[byzantine-faults]].

## Open

- Whether a peer lease is issued by each robot's own broker, or by a broker for the cell, and how revocation reaches a robot that is out of range.
- What a robot does when a peer's grant expires in the middle of a joint motion: VDA 5050 stops by default with a critical error when a release is lost ([[2026-vda-interface-communication-mobile]], §6.9). The same rule is a candidate for zOS.
- How the weapons declaration in Section 6 of the paper applies to swarms. Since version 2026-12-25-v0.20 the paragraph says that it holds for robots that coordinate, on a factory floor or in a swarm of drones; what that means for the reference design is not stated.
