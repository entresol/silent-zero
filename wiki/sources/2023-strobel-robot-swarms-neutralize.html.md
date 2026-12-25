# Robot swarms neutralize harmful Byzantine robots using a blockchain-based token economy

> A token economy neutralises Byzantine robots, on up to 24 real robots and 120 simulated. test, full text (authors’ manuscript).

Source · Strobel, Pacheco and Dorigo 2023 · LLM reviewed · updated 2026-12-25 · https://silentzero.ooo/wiki/sources/2023-strobel-robot-swarms-neutralize.html

Volker Strobel, Alexandre Pacheco and Marco Dorigo (IRIDIA, Université Libre de Bruxelles), *Science Robotics* 8, eabm4636, 28 June 2023 (date from Crossref). [Article](https://doi.org/10.1126/scirobotics.abm4636). Read in full from the authors' manuscript in the ULB repository (DI-fusion), 50 pages with the supplementary material; it is not the journal's typeset version, and page or figure numbers may differ from it. The plots were read through their captions and the text.

## What it shows

- **Real robots and simulation.** Experiments with up to 24 physical Pi-puck robots, and with up to 120 simulated robots for scalability and up to 600 minutes for long-term behaviour (abstract, Introduction, Table 1). Experiments with 48 or more robots and the long runs are simulation only (Figure 5, Experiments 2c and 2d).
- **Token economy.** A smart contract charges 40 tokens for each estimate, refunds and rewards accepted estimates, and lets rejected ones forfeit their stake; an estimate is rejected when it differs by more than 0.2 from the current swarm estimate. Robots also receive a "universal basic income" at blocks numbered by powers of two, so that all can take part at first (Materials and Methods). Byzantine robots, whose estimates are rejected, "soon run out of crypto tokens" (abstract).
- **Byzantine robots.** With 24 robots, 0, 3, 6 or 9 of them Byzantine, always sending "0 % white tiles" against a true 25%: with none, the median absolute error is 0.6% on real robots and in simulation (0.5% for a baseline without blockchain); with 9 of 24 (37.5%) it "stays below 2.2 %", while the baseline's error rises about linearly. Byzantine robots slow convergence (Experiment 1a, Figure 2). Random wrong values from a Bernoulli or uniform distribution give very similar results, in simulation (Experiment 1b).
- **Scaling.** In a constant arena with 25% Byzantine robots, the median error stays below 2.1% against more than 6.5% for the baseline, and the approach converges even with 8 sparsely connected robots (Experiment 2a). At constant density from 8 to 120 robots the median error stays below 3% and the median convergence time "less than doubles" (Experiment 2b, Figure 5).
- **Costs.** For 120 simulated robots over 600 minutes the chain grows linearly to 73.6 MB; mean bandwidth 2.11 KB/s, or 4.97 KB/s counting only the time robots were in contact, less than 1% of the Wi-Fi module (Discussion). In a preliminary 60-minute run with 8 real robots, the authors estimate against a controller without blockchain that the blockchain software took a mean of 26.0% of the CPU and at most 15.8% of the RAM (Supplementary Results).
- **Consensus protocol.** Proof-of-authority instead of proof-of-work, with each robot a sealer; a block needs at least 15 s after the previous one, and a sealer may sign only one in ⌊N/2⌋ + 1 blocks (Supplementary Methods).

## How

Pi-puck robots (an e-puck with a Raspberry Pi Zero W, 1 GHz, 512 MB RAM, 16 GB SD card), each running geth 1.8.0, connected by a Wi-Fi ad-hoc mesh whose connections are refused beyond 10 cm, measured by the range-and-bearing module, so that only local communication counts (Materials and Methods). The task, as in [Blockchain technology secures robot swarms](https://silentzero.ooo/wiki/sources/2020-strobel-blockchain-technology-secures.html.md), is to estimate the share of white floor tiles. Five repetitions per setting on real robots and twenty in ARGoS simulation, with each simulated robot's container limited to the Pi-puck's 1 GHz and 512 MB (Figure 2; Materials and Methods). A host creates and distributes the genesis block with the contract before each run and does not interact during it (Supplementary Methods).

## Limits

What the authors say:

- The task is simple and "could be performed by a single robot"; the contract "could be circumvented by smarter Byzantine robots" (Discussion, "Challenges"). The supplement names eavesdropping, sending values close to others', as one such attack, whose effect is "likely limited" because estimates must stay within ±0.2.
- The swarm is closed: its size is fixed and all robots are sealers. With robots that join or belong to different owners, Sybil attacks become "in principle possible", and a permissioned chain needs an entity that grants permission (Discussion).
- Network partitions could be exploited to gain a relative majority; if an attacker controls more than 50% of the robots, the information on the chain "is no longer trustworthy", "a limitation that is inherent to the chosen technology" (Discussion).
- Blocks add delay; the contract did not handle low-level control, and the authors note that "one might choose" to let the contract process safety-critical data while time-critical data is processed locally by the robots (Discussion, "Time delays").

A careful reader adds:

- **One task, one environment, Byzantine robots of three simple kinds.** All tests use the static tile-estimation task.
- **A trusted set-up.** The genesis block, with the list of sealers and the contract, comes from a host before the run. Our reading: the swarm runs without a centre, but it starts from one.
- **The large numbers are simulated.** The 120-robot and 600-minute results are from simulation; the real-robot experiments stop at 24 robots.

## Against the wiki

- [Blockchain technology secures robot swarms](https://silentzero.ooo/wiki/sources/2020-strobel-blockchain-technology-secures.html.md): **extends** to real robots and more robots, and replaces proof-of-work with proof-of-authority.
- [Byzantine faults](https://silentzero.ooo/wiki/concepts/byzantine-faults.html.md): **extends**. A tested Byzantine-tolerant agreement among real robots, which needs more than half of the sealers honest. Our reading: that is less than the two-thirds Lamport's article requires for oral messages, consistent with its result that signed messages lower the bound. It answers the case of many peers, not of one agent inside one robot.
- [The safety path](https://silentzero.ooo/wiki/design/safety-path.html.md), [Real-time loops](https://silentzero.ooo/wiki/design/real-time-loops.html.md): **confirms**. The authors keep low-level, time-critical control out of the consensus layer.
- [Cohesix](https://silentzero.ooo/wiki/systems/cohesix.html.md): **contrasts**. Cohesix puts one Queen above its workers; here no robot outranks another during a run.
- [Multi-robot coordination](https://silentzero.ooo/wiki/concepts/multi-robot-coordination.html.md): the strongest evidence in the sources for coordination among peers that tolerates hostile members, with its limits.

## For Silent Zero

Our reading: the protocol needs from each robot a node with a private key, local radio links and a few tens of percent of a small CPU; it needs nothing from the robot's operating system that a networked user-space component does not have. What a robot under Silent Zero could add is isolation of that key and that node from the robot's agent, so that a compromised agent cannot sign in the robot's name. [Many robots](https://silentzero.ooo/wiki/design/many-robots.html.md) takes this up. No `design/` page changes state.

## Sources

- [Blockchain technology secures robot swarms](https://silentzero.ooo/wiki/sources/2020-strobel-blockchain-technology-secures.html.md)

## Related pages

- [Many robots](https://silentzero.ooo/wiki/design/many-robots.html.md)
- [Real-time loops](https://silentzero.ooo/wiki/design/real-time-loops.html.md)
- [The safety path](https://silentzero.ooo/wiki/design/safety-path.html.md)
- [Byzantine faults](https://silentzero.ooo/wiki/concepts/byzantine-faults.html.md)
- [Multi-robot coordination](https://silentzero.ooo/wiki/concepts/multi-robot-coordination.html.md)
- [Cohesix](https://silentzero.ooo/wiki/systems/cohesix.html.md)
