# Byzantine faults

> A part that may fail in any way, lying included: what Lamport’s article proves and why Silent Zero does not answer with votes; Byzantine robots in swarms, outvoted through a blockchain in simulation and on 24 real robots.

Concept · LLM reviewed · updated 2026-12-25 · 3 sources · https://silentzero.ooo/wiki/concepts/byzantine-faults.html

A component that may fail in any way at all (the article lets traitors "do anything they wish", §1), including by sending conflicting information to different parts of a system or by acting against it. Lamport, Shostak and Pease named the problem with a story of generals, some of them traitors ([Lamport, Shostak and Pease: The Byzantine Generals Problem (1982)](https://silentzero.ooo/wiki/sources/1982-lamport-byzantine-generals-problem.html.md), §1).

## What is known

- With oral messages, whose content the sender controls, agreement among loyal parties is possible only if more than two-thirds of all parties are loyal: m traitors need at least 3m + 1 parties (§2, §3).
- With unforgeable signed messages, agreement is possible for any number of traitors, given that the loyal parties can reach one another (§4, §5).
- The practical use is replication: the same computation on several processors, and a vote (§6).

## In Silent Zero

The paper (Section 1) calls the agent a Byzantine component: it may be wrong, manipulated or hostile. Our reading: the word carries the assumption that nothing about the component's behaviour is trusted. The article's remedy, outvoting the faulty part, does not carry over; Silent Zero bounds what the agent can do instead ([The broker](https://silentzero.ooo/wiki/design/broker.html.md), [The safety path](https://silentzero.ooo/wiki/design/safety-path.html.md)).

## Between robots

When robots coordinate among themselves, the Byzantine party is no longer only an agent inside one machine: another robot may be faulty, hijacked or lying. One group reports that in a simulated swarm of 20 robots a single Byzantine robot already harmed a classical linear consensus protocol, while agreement through a blockchain was largely unaffected with up to seven ([Blockchain technology secures robot swarms](https://silentzero.ooo/wiki/sources/2020-strobel-blockchain-technology-secures.html.md), §6.2.1). On up to 24 real robots with 9 Byzantine ones, a token economy kept the median error below 2.2 per cent ([Robot swarms neutralize harmful Byzantine robots using a blockchain-based token economy](https://silentzero.ooo/wiki/sources/2023-strobel-robot-swarms-neutralize.html.md), Experiment 1a). Both advise keeping time-critical processing off the chain. Our reading: the honest majority of signing robots that the 2023 design needs is a weaker requirement than the two-thirds the article needs for oral messages, which fits its result for signed messages. See [Multi-robot coordination](https://silentzero.ooo/wiki/concepts/multi-robot-coordination.html.md) and [Many robots](https://silentzero.ooo/wiki/design/many-robots.html.md).

## Open questions

- Whether a majority of independent model instances is a useful guard against a manipulated agent. The article's bound counts the faulty parties and needs them to be a minority. A careful reader adds that for several instances of one language model, no source in the wiki tests whether that holds.

## Sources

- [Blockchain technology secures robot swarms](https://silentzero.ooo/wiki/sources/2020-strobel-blockchain-technology-secures.html.md)
- [Lamport, Shostak and Pease: The Byzantine Generals Problem (1982)](https://silentzero.ooo/wiki/sources/1982-lamport-byzantine-generals-problem.html.md)
- [Robot swarms neutralize harmful Byzantine robots using a blockchain-based token economy](https://silentzero.ooo/wiki/sources/2023-strobel-robot-swarms-neutralize.html.md)

## Related pages

- [Many robots](https://silentzero.ooo/wiki/design/many-robots.html.md)
- [The broker](https://silentzero.ooo/wiki/design/broker.html.md)
- [The kernel](https://silentzero.ooo/wiki/design/kernel.html.md)
- [The safety path](https://silentzero.ooo/wiki/design/safety-path.html.md)
- [Multi-robot coordination](https://silentzero.ooo/wiki/concepts/multi-robot-coordination.html.md)
- [misconceptions about real-time computing](https://silentzero.ooo/wiki/sources/1988-stankovic-misconceptions-real-time.html.md)
- [Open Robotics (undated): RMF Core Overview, in "Programming Multiple Robots with ROS 2"](https://silentzero.ooo/wiki/sources/nd-osrf-rmf-core-overview.html.md)
- [VDA 5050 version 2.1.0, the interface between AGVs and a master control](https://silentzero.ooo/wiki/sources/2025-vda-interface-communication-automated.html.md)
