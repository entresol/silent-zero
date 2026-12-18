# human attention in an agent OS layer

> Human attention as a resource of the agent OS layer: 46 papers annotated, five interface requirements including expiring delegation, a prototype without verified delegation or per-person accounting. position, full text.

Source · Goo 2026 · LLM reviewed · updated 2026-12-18 · https://silentzero.ooo/wiki/sources/2026-goo-resource-not-list.html

Taewan Goo, GwonYul JO and TaeHyung Kim (BioNexus Inc., Suwon), "The Resource That Is Not on the List: Human Attention in an Operating System Layer for Agentic AI", arXiv 2612.26007v1 [cs.AI], 16 December 2026. Workshop paper, NeurIPS 2026 workshop "AgenticOS". [arXiv](https://arxiv.org/abs/2612.26007). Read in full except the appendices, which were only searched for the places the text cites.

## What it shows

- **The argument (abstract, §1).** In agentic science, people still review what agents generate, and the reliability of the results rests on that review. The authors argue that human attention should be a measured and managed resource of the agent OS layer, next to machine work. Attention itself cannot be recorded directly; a system can log the review and decision tasks it assigns to people.
- **Annotation of 46 papers (§2, §3.1, Figure 1b).** The papers are ones in which an AI system generated hypotheses or candidates and at least one was validated by wet-lab experiment or public-data analysis (a purposive, selective sample). Four items were annotated: candidates generated (reported in 16 of 46), candidates advanced and who selected them (11 in full, 15 in part), candidates tested (15 in full, 21 in part) and whether the success criterion was fixed in advance (5 papers; not at all in 36). Each item was missing or partial in at least 30 papers. Only five papers allowed a ratio of successes to candidates, and in each, checking the sources showed that the two counts can refer to different objects, populations or generation rounds.
- **Three agent OS proposals compared (§3.1, Table 3).** AIOS, AOS ([Agent Operating Systems](https://silentzero.ooo/wiki/sources/2026-sharma-agent-operating-systems.html.md)) and the proposal by Steinder and Franke ([Towards an Agent Operating System](https://silentzero.ooo/wiki/sources/2026-steinder-towards-agent-operating.html.md)) all require approval or elevated authorization for some actions. AOS also treats approval capacity as a resource and schedules review slots. According to the authors, none records the reviews one particular person still owes, from creation to resolution, so a person's review load cannot be counted.
- **Five interface requirements (§3.2, Table 1).** Non-bypassable placement (after complete mediation, Saltzer and Schroeder), a closed decision set, expiring delegation (authority for a limited scope and duration, so an old grant cannot authorize work indefinitely), external verifiability (inclusion and append-only consistency checks, which the authors say do not establish that a record is complete) and attention accounting (a declared unit, for example a review budget). Each adopts an established mechanism where one exists.
- **The application NOS (§3.3, Table 2).** Nexus Open Science, a research workflow application, records four kinds of human decision (review, adoption, hold, stage decision) with the authenticated actor, time and the evidence concerned (a run hash, or a stage report for a stage decision); researchers can also log self-reported effort minutes. Content hashes of runs give external verifiability a basis. Adopting a direct analysis needs a prior review of the same run. A gate before new analysis, on some paths, and a configured gate before submission to the agent runtime are a partial basis for non-bypassable placement; mediation of every governed path remains open. The mechanisms were not evaluated together as one end-to-end deployment. Expiring, revocable grants to agents have no verified basis in NOS, and per-person attention accounting is not verified either. Unit tests used synthetic fixtures and a fake provider; real-runner checks were not run. NOS is in closed beta; the authors plan to release the source.

## How

An exploratory annotation (two language models annotated every paper independently, the authors re-annotated a blinded sample of 9, §2), a reading of three agent OS proposals, an interface design, the application NOS, and a separate prototype in Appendix D that tests selected enforcement conditions (its results are not NOS evaluations, §3.2). No measurement of human attention, review time or decision quality in a deployed workflow (§4).

## Limits

The authors state these (§4). The annotation has low agreement on two items (κ of 0.32 and 0.13 on the first 29 papers), twelve abstract-only readings, a human check on 9 papers only, and does not support prevalence claims. The comparison of agent OS proposals is purposive and shows neither universal absence nor the superiority of any policy. A recorded decision does not establish meaningful oversight. It also lists model annotators, procedural changes and incomplete records. None of the effects of the policies it lists (grouping or prioritizing reviews, reviewer budgets, deferral and others) has been shown.

A careful reader adds the following (inference). The setting is automated science, not robots or code agents; the paper tests no attack such as prompt injection (Appendix D tests selected enforcement conditions only). It is a workshop paper by one company about its own product.

## Against the wiki

- [Agent operating systems](https://silentzero.ooo/wiki/concepts/agent-operating-systems.html.md): **extends** with a criterion, the load a design places on a person. The paper says of three proposals that they do not record it; the wiki's other designs were not part of its comparison.
- [Agent Operating Systems](https://silentzero.ooo/wiki/sources/2026-sharma-agent-operating-systems.html.md): **bears on**. The paper reads AOS as treating approval capacity as a managed resource.
- [AaOS](https://silentzero.ooo/wiki/sources/2026-huang-agent-runs-ring.html.md): **bears on**. AaOS lists attacks on the operator, such as fatigue, as out of scope; this paper makes the operator's load its subject.
- [Prompt injection](https://silentzero.ooo/wiki/concepts/prompt-injection.html.md): **no change**. No attack such as prompt injection is tested.

## For Silent Zero

- [The broker](https://silentzero.ooo/wiki/design/broker.html.md): **bears on, no change of state**. Our reading: the broker turns human intent into bounded authority, so how often it must ask a person, and how it expires a grant, belong to its design. The paper's requirement of expiring delegation names what the broker is meant to do and says that it has no verified basis in NOS. The page is at its size limit and is not changed.

## Related pages

- [The broker](https://silentzero.ooo/wiki/design/broker.html.md)
- [Agent operating systems](https://silentzero.ooo/wiki/concepts/agent-operating-systems.html.md)
- [Prompt injection](https://silentzero.ooo/wiki/concepts/prompt-injection.html.md)
- [AaOS](https://silentzero.ooo/wiki/sources/2026-huang-agent-runs-ring.html.md)
- [Agent Operating Systems](https://silentzero.ooo/wiki/sources/2026-sharma-agent-operating-systems.html.md)
- [Towards an Agent Operating System](https://silentzero.ooo/wiki/sources/2026-steinder-towards-agent-operating.html.md)
