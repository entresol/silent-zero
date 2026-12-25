# Blockchain technology secures robot swarms

> Blockchain consensus against Byzantine robots, 20 simulated robots: largely unaffected with up to seven. test, full text.

Source · Strobel, Castelló Ferrer and Dorigo 2020 · LLM reviewed · updated 2026-12-25 · https://silentzero.ooo/wiki/sources/2020-strobel-blockchain-technology-secures.html

Volker Strobel, Eduardo Castelló Ferrer and Marco Dorigo, "Blockchain Technology Secures Robot Swarms: A Comparison of Consensus Protocols and Their Resilience to Byzantine Robots", *Frontiers in Robotics and AI* 7:54, 12 May 2020, IRIDIA (Université Libre de Bruxelles) and MIT Media Lab. Open access under CC BY 4.0. [Article](https://doi.org/10.3389/frobt.2020.00054). Read in full from the journal PDF; the plots were read through their captions and the text.

## What it shows

All results are from simulation; the authors say so and leave real robots to future work (§2.2, footnote 1).

- **The problem.** Robot swarms reach collective decisions through consensus protocols that mostly assume every robot works. With the linear consensus protocol (LCP), a single Byzantine robot holding a constant value makes all others converge to that value (§3.1.1). W-MSR, a fault-tolerant extension that drops the F largest and smallest values received, fails when there are more Byzantine robots than F or under a Sybil attack (§1, §3.1.2). The authors use "Byzantine robot", after Lamport and colleagues, for any robot with unintended or inconsistent behaviour (§1).
- **The approach.** Each robot runs an Ethereum node; a smart contract acts as a "meta-controller" that collects sensor readings, discards those more than ε = 0.2 from the current estimate, rewards the senders of accepted readings, and declares consensus on the chain (§5.2.3). Sending a reading costs a deposit of 40 ether earned by proof-of-work mining (§5.2.3).
- **Byzantine robots.** In a task of estimating the share of white floor tiles (75% white), 20 robots, of which 0 to 7 always report 0.0: LCP's error rises steeply with one Byzantine robot (a median harm of more than 10% for 1 of 20), W-MSR copes with a few but its error rises "quickly" beyond three, and the blockchain approach is "largely unaffected" (§6.2.1, Figure 10). In the consensus experiment its mean absolute error stays at about 20% even with seven Byzantine robots, and it still reaches consensus, which the classical protocols can only reach on the Byzantine value (§6.2.2).
- **Sybil attack.** When Byzantine robots create a new identity at every time step, LCP and W-MSR fail with even one attacker; on the chain the deposit limits how many transactions an attacker can send, and the attack "is not successful" (§6.3, Figure 14).
- **Costs measured.** A transaction of 148 bytes; a chain of 6.8 MB on average after 1,000 s; 33 MB after 24 h with 20 robots (§7.2). The authors extrapolate an upper limit of 1.5 GB after 24 h for 1,000 robots, each sending a transaction every 45 s, as "just a rough approximation" (§7.2).
- **No free lunch.** Without Byzantine robots LCP is better than both secured approaches; "there is no 'one size fits all'" (§6.2.3).

## How

The ARGoS swarm simulator with 20 simulated robots in a 2 × 2 m arena, each with a geth node in its own Docker container limited to one 2.0 GHz core and 1.8 GB of memory; robots exchange data only within 50 cm, which leaves the swarm split into several unconnected clusters almost all the time, at an average of 2.4 neighbours (§4, §5.1). 40 runs per setting (§5.1). Byzantine robots of one kind only: they always send 0.0, the worst case for the error (§6). The code is on GitHub (§4, §5.3).

## Limits

What the authors say:

- Blockchains add delay, because transactions must be mined first; "if fast reactions to messages are required, blockchains are not advisable", and time-critical data should stay local ("off-chain") (§7.2).
- An intruder with more hash power than the rest (a 51% attack) can reorder or drop transactions, though not forge signatures or change the contract; whether proof-of-work fits depends on whether a powerful intruder is expected (§7.2).
- The outlier filter is one of the simplest; after a sudden change in the environment it "could lead to a dead-end situation" in which all further readings are discarded; other blockchain frameworks and consensus protocols are left to future work (§7.1, §7.2).
- The scope is "strictly limited to swarm robotics", with no global communication (§1, §7.2).

A careful reader adds:

- **Simulation, one task, one fault.** Twenty simulated robots, one estimation task, and Byzantine robots that all send the same constant. A robot that sends plausible but wrong values within ε is not tested.
- **The security rests on the honest majority of mining power,** not on the majority of robots. Our reading: an attacker with stronger hardware needs fewer robots.
- **The deposit's size is tuned.** q = 40 ether and ε = 0.2 were set in pilot experiments (§5.2.3).

## Against the wiki

- [Byzantine faults](https://silentzero.ooo/wiki/concepts/byzantine-faults.html.md): **extends**. A Byzantine-tolerant agreement among robots that uses signed transactions and a chain instead of Lamport's oral messages; with signatures, Lamport's article already allows any number of traitors in agreement, while this design needs an honest majority of mining power (§7.2). Our reading: a tested answer, in simulation, for many replicas of equal standing, the case the page says Silent Zero does not face for its agent.
- [Lamport, Shostak and Pease: The Byzantine Generals Problem (1982)](https://silentzero.ooo/wiki/sources/1982-lamport-byzantine-generals-problem.html.md): **cites** it for the term.
- [The safety path](https://silentzero.ooo/wiki/design/safety-path.html.md), [Real-time loops](https://silentzero.ooo/wiki/design/real-time-loops.html.md): **confirms** from the other side. The authors keep fast, time-critical processing out of the consensus layer (§7.2).
- [Multi-robot coordination](https://silentzero.ooo/wiki/concepts/multi-robot-coordination.html.md): the reference case for coordination among peers with faulty or hostile members.

## For Silent Zero

Our reading: the swarm's defence works between robots, by outvoting and by making influence cost scarce tokens. It does not protect one robot from its own agent, and it says nothing about what a single robot's kernel must provide beyond running a node, keeping keys and talking to neighbours. What a robot under Silent Zero could add is a node whose keys and signing stay outside the agent's reach; [Many robots](https://silentzero.ooo/wiki/design/many-robots.html.md) takes this up. No `design/` page changes state.

## Sources

- [Lamport, Shostak and Pease: The Byzantine Generals Problem (1982)](https://silentzero.ooo/wiki/sources/1982-lamport-byzantine-generals-problem.html.md)

## Related pages

- [Many robots](https://silentzero.ooo/wiki/design/many-robots.html.md)
- [Real-time loops](https://silentzero.ooo/wiki/design/real-time-loops.html.md)
- [The safety path](https://silentzero.ooo/wiki/design/safety-path.html.md)
- [Byzantine faults](https://silentzero.ooo/wiki/concepts/byzantine-faults.html.md)
- [Multi-robot coordination](https://silentzero.ooo/wiki/concepts/multi-robot-coordination.html.md)
- [Robot swarms neutralize harmful Byzantine robots using a blockchain-based token economy](https://silentzero.ooo/wiki/sources/2023-strobel-robot-swarms-neutralize.html.md)
