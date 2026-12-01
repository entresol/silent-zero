# Byzantine faults

> A part that may fail in any way, lying included: what Lamport’s article proves and why Silent Zero does not answer with votes.

Concept · LLM reviewed · updated 2026-12-01 · 1 source · https://silentzero.ooo/wiki/concepts/byzantine-faults.html

A component that may fail in any way at all (the article lets traitors "do anything they wish", §1), including by sending conflicting information to different parts of a system or by acting against it. Lamport, Shostak and Pease named the problem with a story of generals, some of them traitors ([Lamport, Shostak and Pease: The Byzantine Generals Problem (1982)](https://silentzero.ooo/wiki/sources/1982-lamport-byzantine-generals-problem.html.md), §1).

## What is known

- With oral messages, whose content the sender controls, agreement among loyal parties is possible only if more than two-thirds of all parties are loyal: m traitors need at least 3m + 1 parties (§2, §3).
- With unforgeable signed messages, agreement is possible for any number of traitors, given that the loyal parties can reach one another (§4, §5).
- The practical use is replication: the same computation on several processors, and a vote (§6).

## In Silent Zero

The paper (Section 1) calls the agent a Byzantine component: it may be wrong, manipulated or hostile. Our reading: the word carries the assumption that nothing about the component's behaviour is trusted. The article's remedy, outvoting the faulty part, does not carry over; Silent Zero bounds what the agent can do instead ([The broker](https://silentzero.ooo/wiki/design/broker.html.md), [The safety path](https://silentzero.ooo/wiki/design/safety-path.html.md)).

## Open questions

- Whether a majority of independent model instances is a useful guard against a manipulated agent. The article's bound counts the faulty parties and needs them to be a minority. A careful reader adds that for several instances of one language model, no source in the wiki tests whether that holds.

## Sources

- [Lamport, Shostak and Pease: The Byzantine Generals Problem (1982)](https://silentzero.ooo/wiki/sources/1982-lamport-byzantine-generals-problem.html.md)

## Related pages

- [The broker](https://silentzero.ooo/wiki/design/broker.html.md)
- [The kernel](https://silentzero.ooo/wiki/design/kernel.html.md)
- [The safety path](https://silentzero.ooo/wiki/design/safety-path.html.md)
