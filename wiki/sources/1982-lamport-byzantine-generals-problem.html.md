# Lamport, Shostak and Pease: The Byzantine Generals Problem (1982)

> The Byzantine generals: agreement needs more than two-thirds loyal with oral messages, any number with signatures. proof, full text.

Source · LLM reviewed · updated 2026-12-01 · https://silentzero.ooo/wiki/sources/1982-lamport-byzantine-generals-problem.html

ACM Transactions on Programming Languages and Systems 4(3), pp. 382–401, from SRI International. Read in full from the journal PDF. The figures did not extract as text and were not read. The extracted text of the proofs is garbled in places, so the proofs were followed through their statements, not line by line.

## What it shows

- **The problem.** Several generals, some of them traitors, must agree on a plan by messenger. Condition IC1: all loyal lieutenants obey the same order. Condition IC2: if the commander is loyal, every loyal lieutenant obeys his order. The traitors "may do anything they wish" (§1).
- **Oral messages.** An oral message is one whose content the sender fully controls. With such messages the problem is solvable only if more than two-thirds of the generals are loyal; three generals cannot handle one traitor, and no solution with fewer than 3m + 1 generals copes with m traitors (§2, proved by reduction to the three-general case). The authors say the same bound holds for agreeing only approximately on an attack time (§2).
- **An algorithm.** OM(m) solves the problem for 3m + 1 or more generals and at most m traitors (Theorem 1, §3). It assumes a message system in which every sent message is delivered, the receiver knows the sender, and a missing message is detected (A1 to A3, §3).
- **Signed messages.** With unforgeable written messages the problem is solvable for any number of generals and traitors (abstract; algorithm SM(m), Theorem 2, §4). Where not every general can reach every other, it is solvable if the loyal generals form a connected graph (Theorem 4 and corollary, §5).
- **Application.** Other than intrinsically reliable circuit components, the only way the authors know to build a reliable computer system is to compute the same result on several processors and take a majority vote; the processors must then use the same input, which is the interactive-consistency problem (§6). A faulty input device can still give meaningless values; the solution only makes all processors use the same one (§6).

## How

A mathematical argument in the language of a story. The authors prove an impossibility, give algorithms and prove them correct; they build and measure nothing.

## Limits

First what the authors say. The solutions rest on the message assumptions, and §6 discusses how far real systems meet them: a communication failure cannot be told from a processor failure under oral messages, so OM(m) tolerates at most m failures of either kind.

A careful reader adds that the result concerns agreement among replicas under a bound on the number of faulty ones. It says nothing about a single component that is faulty and cannot be replicated or outvoted.

## Against the wiki

- [Byzantine faults](https://silentzero.ooo/wiki/concepts/byzantine-faults.html.md): **creates** the page.
- [The safety path](https://silentzero.ooo/wiki/design/safety-path.html.md): **extends** as vocabulary only. The page's split between an agent that proposes and a loop that disposes does not use the article's methods; see below.

## For Silent Zero

The paper (Section 1) uses "Byzantine" for an agent that may be wrong, manipulated or hostile, and cites this article for the word. Confirmed as the paper's use of the term: the traitors of the article behave arbitrarily, including lying. Our reading: the article's remedy, redundant replicas that vote, is not what Silent Zero does. Silent Zero does not make the agent agree with copies of itself; it bounds what the agent's output can do ([The broker](https://silentzero.ooo/wiki/design/broker.html.md), [The safety path](https://silentzero.ooo/wiki/design/safety-path.html.md)). No design page changes state.

## Related pages

- [Many robots](https://silentzero.ooo/wiki/design/many-robots.html.md)
- [The broker](https://silentzero.ooo/wiki/design/broker.html.md)
- [The safety path](https://silentzero.ooo/wiki/design/safety-path.html.md)
- [Byzantine faults](https://silentzero.ooo/wiki/concepts/byzantine-faults.html.md)
- [Blockchain technology secures robot swarms](https://silentzero.ooo/wiki/sources/2020-strobel-blockchain-technology-secures.html.md)
- [misconceptions about real-time computing](https://silentzero.ooo/wiki/sources/1988-stankovic-misconceptions-real-time.html.md)
