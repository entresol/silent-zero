# Information-flow control

> Labels for where data came from and who may see it; FIDES and CaMeL for agents; explicit flows only; refusals as a channel; Agent libOS; SPA and GAAP across tasks.

Concept · LLM reviewed · updated 2026-12-04 · 12 sources · https://silentzero.ooo/wiki/concepts/information-flow-control.html

Every piece of data carries labels for where it came from (integrity) and who may see it (confidentiality), and labels propagate with the data. A policy then decides from the labels whether an action may proceed, for instance whether an agent may send an email after reading an untrusted one ([Securing AI agents with information-flow control](https://silentzero.ooo/wiki/sources/2025-costa-securing-ai-agents.html.md), §1).

## For agents

- **FIDES** tracks labels through the planner and assigns policies per tool and checks them before each call: the decision to take a consequential action is never based on untrusted data (noninterference for integrity), and there is no explicit flow of confidential data to where it may not go (explicit secrecy). Implicit flows, through control decisions that depend on secrets, are deliberately left open ([Securing AI agents with information-flow control](https://silentzero.ooo/wiki/sources/2025-costa-securing-ai-agents.html.md), §4).
- **CaMeL** attaches provenance and allowed readers to every value and checks them before tool calls; its strict mode closes the channel through loops, while some exceptions an adversary triggers through tool data stay open ([Defeating Prompt Injections by Design (CaMeL)](https://silentzero.ooo/wiki/sources/2025-debenedetti-defeating-prompt-injections.html.md), §7).
- Both keep untrusted text away from the part that decides, and both stop the attacks of the AgentDojo benchmark within their policies, at some cost in completed tasks ([Securing AI agents with information-flow control](https://silentzero.ooo/wiki/sources/2025-costa-securing-ai-agents.html.md), [Defeating Prompt Injections by Design (CaMeL)](https://silentzero.ooo/wiki/sources/2025-debenedetti-defeating-prompt-injections.html.md)).

- **Agent libOS** joins labels conservatively (highest sensitivity, lowest integrity), clears each external recipient against a registry the host owns, and lets a person release one payload to one recipient without changing its label. It does not trust the plan and does not claim noninterference ([Agent libOS](https://silentzero.ooo/wiki/sources/2026-zhang-agent-libos-runtime.html.md), §3.3, §3.4, §8.3).
- **AgenticOS** proposes labels on inputs and rules at output interfaces, with human confirmation for high-risk flows; it is a design without implementation ([AgenticOS](https://silentzero.ooo/wiki/sources/2026-zhao-agenticos-intent-oriented.html.md), §3.4).
- A June 2026 survey of such defences calls the assignment of the first label the trusted base of every scheme, and finds it under-specified in all of them ([adaptive evaluation of out-of-band defenses](https://silentzero.ooo/wiki/sources/2026-narisetty-adaptive-evaluation-out.html.md), §8.2).

CaMeLoT turns CaMeL's provenance into a conservative static taint on the plan (anything undecidable before execution counts as tainted) and does not handle reader sets, so confidentiality, directly, leaving them to CaMeL at run time ([CaMeLoT, a static check of an agent's plan on top of CaMeL](https://silentzero.ooo/wiki/sources/2026-nikolaou-camelot-camel-orchestrated.html.md), §3.2 for the lattice and taint rule; §3, §4, §5.1 for reader sets). PACE combines a minimum cut over declared flow edges with effect-authority checks, takes origin labels from deployment assignment as a stated premise, and says it does not establish noninterference ([PACE, provenance-aware capability enforcement](https://silentzero.ooo/wiki/sources/2026-li-pace-provenance-aware.html.md), §4.4, C.6).

Two preprints of 2026 take the labels across more than one task. SPA labels every stored result with confidentiality and integrity, lets a later planner see only metadata about it, and runs one complete plan per query. With the check on, attack success was 0.0 and 0.2 per cent on AgentDojo and its multi-query extension, and baseline utility in its concrete mode fell from 53.0 to 29.0 and from 62.5 to 35.3 per cent; attack success was at most 0.4 and 0.6 per cent also with the check off, and the authors call their attack a weak probe ([SPA, plan-first information-flow control for agents that persist](https://silentzero.ooo/wiki/sources/2026-girrens-spa-securing-persistent.html.md), abstract, §7.4, §7.5). GAAP tracks individual private data items, keeps a persistent log of what was disclosed to whom and treats later answers from that party as possibly carrying it; it guards confidentiality only and assumes no trust in the model or the prompt; its annotations of tool semantics are trusted because they are open to audit, and our reading adds that the guarantee therefore rests on them and on the user's answers ([GAAP, an execution environment that keeps private data from leaving without consent](https://silentzero.ooo/wiki/sources/2026-stanley-ai-agent-execution.html.md), §1.1, §4, §5.5).

A May 2026 position paper names the limit of this family as scale: each new tool needs its policy written by hand, which it calls impractical for ecosystems with many third-party skills. It rates CaMeL as fully enforcing data flow integrity and Progent as full for data flow integrity, with guarantees relative to the policy ([Securing LLM agents needs intent-to-execution integrity](https://silentzero.ooo/wiki/sources/2026-qu-securing-llm-agents.html.md), §3.1, §4); a position paper, no tests.

AGATE, a harness-level gate, matches content rather than carrying labels (our reading). It registers read content and paths and matches them against the fields of outgoing calls; a rewritten parameter broke the match in one of its cases, and six of eleven benign scenarios contained denials, five of the eight events from legitimate reuse of file content ([AGATE, a provenance-based gate for LLM agents](https://silentzero.ooo/wiki/sources/2026-zhang-agate-provenance-based.html.md), §6.2, §6.4).

## Authority is not information flow

Our reading: capabilities limit what a component can reach; labels limit where data may go once it is reached. A deceived agent with narrow capabilities can still leak what it holds through a channel it is allowed to use. The Silent Zero paper makes the same point (Section 6) and cites [Securing AI agents with information-flow control](https://silentzero.ooo/wiki/sources/2025-costa-securing-ai-agents.html.md) for adding information-flow control.

## Open questions

- Where labels would be enforced in Silent Zero: in the [The broker](https://silentzero.ooo/wiki/design/broker.html.md), in the agent's runtime, or both.
- A refusal is a flow too. A 2026 preprint argues that what an agent infers from a denied tool call leaves no trace for flat tracking over successful calls, naming FIDES as the closest system, and proposes recording denials as events in a provenance graph; its evidence is three constructed scenarios and it does not claim full non-interference for implicit flows ([Causality laundering](https://silentzero.ooo/wiki/sources/2026-chinaei-causality-laundering-denial.html.md), §2.5, §7.6). For Silent Zero: what the broker's replies to refused requests disclose.
- Whether strict integrity labels can keep their protection at a smaller cost in rejected plans. SPA names field-level labels, argument-specific rules and scoped endorsement as ways to try ([SPA, plan-first information-flow control for agents that persist](https://silentzero.ooo/wiki/sources/2026-girrens-spa-securing-persistent.html.md), limitations section).
- Implicit flows and timing: what the agent's runtime leaks below the labels. See [Time protection](https://silentzero.ooo/wiki/concepts/time-protection.html.md).

## Sources

- [adaptive evaluation of out-of-band defenses](https://silentzero.ooo/wiki/sources/2026-narisetty-adaptive-evaluation-out.html.md)
- [AGATE, a provenance-based gate for LLM agents](https://silentzero.ooo/wiki/sources/2026-zhang-agate-provenance-based.html.md)
- [Agent libOS](https://silentzero.ooo/wiki/sources/2026-zhang-agent-libos-runtime.html.md)
- [AgenticOS](https://silentzero.ooo/wiki/sources/2026-zhao-agenticos-intent-oriented.html.md)
- [CaMeLoT, a static check of an agent's plan on top of CaMeL](https://silentzero.ooo/wiki/sources/2026-nikolaou-camelot-camel-orchestrated.html.md)
- [Causality laundering](https://silentzero.ooo/wiki/sources/2026-chinaei-causality-laundering-denial.html.md)
- [Defeating Prompt Injections by Design (CaMeL)](https://silentzero.ooo/wiki/sources/2025-debenedetti-defeating-prompt-injections.html.md)
- [GAAP, an execution environment that keeps private data from leaving without consent](https://silentzero.ooo/wiki/sources/2026-stanley-ai-agent-execution.html.md)
- [PACE, provenance-aware capability enforcement](https://silentzero.ooo/wiki/sources/2026-li-pace-provenance-aware.html.md)
- [Securing AI agents with information-flow control](https://silentzero.ooo/wiki/sources/2025-costa-securing-ai-agents.html.md)
- [Securing LLM agents needs intent-to-execution integrity](https://silentzero.ooo/wiki/sources/2026-qu-securing-llm-agents.html.md)
- [SPA, plan-first information-flow control for agents that persist](https://silentzero.ooo/wiki/sources/2026-girrens-spa-securing-persistent.html.md)

## Related pages

- [The broker](https://silentzero.ooo/wiki/design/broker.html.md)
- [Object capabilities](https://silentzero.ooo/wiki/concepts/object-capabilities.html.md)
- [Prompt injection](https://silentzero.ooo/wiki/concepts/prompt-injection.html.md)
- [Time protection](https://silentzero.ooo/wiki/concepts/time-protection.html.md)
- [Intent-bound capabilities (IntentCap and its neighbour)](https://silentzero.ooo/wiki/systems/intentcap.html.md)
- [agent capabilities should follow task intent (IntentCap)](https://silentzero.ooo/wiki/sources/2026-zheng-llm-agent-capabilities.html.md)
- [AgentKernel](https://silentzero.ooo/wiki/sources/2026-zou-agentkernel-trust-native.html.md)
- [Can CaMeLs Talk?](https://silentzero.ooo/wiki/sources/2026-peters-gill-can-camels.html.md)
- [DelegateGuard, purpose-bound capabilities for delegated agents](https://silentzero.ooo/wiki/sources/2026-tran-truong-delegateguard-purpose-bound.html.md)
- [prompt-injection defences against the agent's own model](https://silentzero.ooo/wiki/sources/2026-chaklosh-agents-model-attacker.html.md)
- [Taming AI Agents with seL4](https://silentzero.ooo/wiki/sources/2026-alhindi-taming-ai-agents.html.md)
- [Towards an Agent Operating System](https://silentzero.ooo/wiki/sources/2026-steinder-towards-agent-operating.html.md)
