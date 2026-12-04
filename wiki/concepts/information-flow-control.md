---
type: concept
status: reviewed
sources: [2025-costa-securing-ai-agents, 2025-debenedetti-defeating-prompt-injections, 2026-chinaei-causality-laundering-denial, 2026-zhang-agent-libos-runtime, 2026-zhao-agenticos-intent-oriented, 2026-narisetty-adaptive-evaluation-out, 2026-nikolaou-camelot-camel-orchestrated, 2026-li-pace-provenance-aware, 2026-girrens-spa-securing-persistent, 2026-stanley-ai-agent-execution, 2026-qu-securing-llm-agents, 2026-zhang-agate-provenance-based]
glossary: Information-flow control
updated: 2026-12-04
---

# Information-flow control

Every piece of data carries labels for where it came from (integrity) and who may see it (confidentiality), and labels propagate with the data. A policy then decides from the labels whether an action may proceed, for instance whether an agent may send an email after reading an untrusted one ([[2025-costa-securing-ai-agents]], §1).

## For agents

- **FIDES** tracks labels through the planner and assigns policies per tool and checks them before each call: the decision to take a consequential action is never based on untrusted data (noninterference for integrity), and there is no explicit flow of confidential data to where it may not go (explicit secrecy). Implicit flows, through control decisions that depend on secrets, are deliberately left open ([[2025-costa-securing-ai-agents]], §4).
- **CaMeL** attaches provenance and allowed readers to every value and checks them before tool calls; its strict mode closes the channel through loops, while some exceptions an adversary triggers through tool data stay open ([[2025-debenedetti-defeating-prompt-injections]], §7).
- Both keep untrusted text away from the part that decides, and both stop the attacks of the AgentDojo benchmark within their policies, at some cost in completed tasks ([[2025-costa-securing-ai-agents]], [[2025-debenedetti-defeating-prompt-injections]]).

- **Agent libOS** joins labels conservatively (highest sensitivity, lowest integrity), clears each external recipient against a registry the host owns, and lets a person release one payload to one recipient without changing its label. It does not trust the plan and does not claim noninterference ([[2026-zhang-agent-libos-runtime]], §3.3, §3.4, §8.3).
- **AgenticOS** proposes labels on inputs and rules at output interfaces, with human confirmation for high-risk flows; it is a design without implementation ([[2026-zhao-agenticos-intent-oriented]], §3.4).
- A June 2026 survey of such defences calls the assignment of the first label the trusted base of every scheme, and finds it under-specified in all of them ([[2026-narisetty-adaptive-evaluation-out]], §8.2).

CaMeLoT turns CaMeL's provenance into a conservative static taint on the plan (anything undecidable before execution counts as tainted) and does not handle reader sets, so confidentiality, directly, leaving them to CaMeL at run time ([[2026-nikolaou-camelot-camel-orchestrated]], §3.2 for the lattice and taint rule; §3, §4, §5.1 for reader sets). PACE combines a minimum cut over declared flow edges with effect-authority checks, takes origin labels from deployment assignment as a stated premise, and says it does not establish noninterference ([[2026-li-pace-provenance-aware]], §4.4, C.6).

Two preprints of 2026 take the labels across more than one task. SPA labels every stored result with confidentiality and integrity, lets a later planner see only metadata about it, and runs one complete plan per query. With the check on, attack success was 0.0 and 0.2 per cent on AgentDojo and its multi-query extension, and baseline utility in its concrete mode fell from 53.0 to 29.0 and from 62.5 to 35.3 per cent; attack success was at most 0.4 and 0.6 per cent also with the check off, and the authors call their attack a weak probe ([[2026-girrens-spa-securing-persistent]], abstract, §7.4, §7.5). GAAP tracks individual private data items, keeps a persistent log of what was disclosed to whom and treats later answers from that party as possibly carrying it; it guards confidentiality only and assumes no trust in the model or the prompt; its annotations of tool semantics are trusted because they are open to audit, and our reading adds that the guarantee therefore rests on them and on the user's answers ([[2026-stanley-ai-agent-execution]], §1.1, §4, §5.5).

A May 2026 position paper names the limit of this family as scale: each new tool needs its policy written by hand, which it calls impractical for ecosystems with many third-party skills. It rates CaMeL as fully enforcing data flow integrity and Progent as full for data flow integrity, with guarantees relative to the policy ([[2026-qu-securing-llm-agents]], §3.1, §4); a position paper, no tests.

AGATE, a harness-level gate, matches content rather than carrying labels (our reading). It registers read content and paths and matches them against the fields of outgoing calls; a rewritten parameter broke the match in one of its cases, and six of eleven benign scenarios contained denials, five of the eight events from legitimate reuse of file content ([[2026-zhang-agate-provenance-based]], §6.2, §6.4).

## Authority is not information flow

Our reading: capabilities limit what a component can reach; labels limit where data may go once it is reached. A deceived agent with narrow capabilities can still leak what it holds through a channel it is allowed to use. The zOS paper makes the same point (Section 6) and cites [[2025-costa-securing-ai-agents]] for adding information-flow control.

## Open questions

- Where labels would be enforced in zOS: in the [[broker]], in the agent's runtime, or both.
- A refusal is a flow too. A 2026 preprint argues that what an agent infers from a denied tool call leaves no trace for flat tracking over successful calls, naming FIDES as the closest system, and proposes recording denials as events in a provenance graph; its evidence is three constructed scenarios and it does not claim full non-interference for implicit flows ([[2026-chinaei-causality-laundering-denial]], §2.5, §7.6). For zOS: what the broker's replies to refused requests disclose.
- Whether strict integrity labels can keep their protection at a smaller cost in rejected plans. SPA names field-level labels, argument-specific rules and scoped endorsement as ways to try ([[2026-girrens-spa-securing-persistent]], limitations section).
- Implicit flows and timing: what the agent's runtime leaks below the labels. See [[time-protection]].
