# SPA, plan-first information-flow control for agents that persist

> SPA: plan-first information-flow control with labelled stored results; attack success 0.0 and 0.2 per cent against one benchmark attack, baseline utility 53.0 to 29.0 per cent in concrete mode. test, partly read.

Source · Girrens and Wang 2026 · LLM reviewed · updated 2026-12-02 · https://silentzero.ooo/wiki/sources/2026-girrens-spa-securing-persistent.html

Dylan Girrens and Guangjing Wang (University of South Florida). "SPA: Securing Persistent LLM Agents Across Queries with Plan-First Information-Flow Control", arXiv 2608.27234v2 [cs.CR], 4 September 2026 (v1 27 August). A preprint. [arXiv](https://arxiv.org/abs/2608.27234). I read the abstract, introduction, threat model, design overview, results, limitations and conclusion; the DSL grammar, the lattice rules and most appendices only in outline. No claim below rests on those parts.

## What it shows

The authors say existing defences address only part of the problem; [Defeating Prompt Injections by Design (CaMeL)](https://silentzero.ooo/wiki/sources/2025-debenedetti-defeating-prompt-injections.html.md) (CaMeL) is a plan-first design whose benchmark resets state between tasks (§1). They ask what happens when an agent keeps results across queries: a payload stored on Monday can steer the plan or fill a tool argument on Tuesday (Figure 1, §1).

- **The design.** The planner runs once per query, before any tool, and writes a complete plan in a restricted declarative language with six step forms. A deterministic interpreter then runs it and cannot add, remove or reorder steps. Tool outputs and stored payloads never go back to the planner (§1, §4.1). Each value carries a pair of labels, confidentiality (public or private) and integrity (trusted or untrusted), and a tool runs only when its inputs and the control context meet its policy (§1, §3, §4).
- **Persistence.** Results are stored as labelled artifacts. A later planner sees only schemas and semantic metadata. Retrieving a payload restores its stored label (§1, §3).
- **Attack success.** Under AgentDojo's `tool_knowledge` attack, attack success is 0.0 per cent on single-query AgentDojo and 0.2 per cent on the authors' multi-query extension AgentDojo-MQ, with the information-flow control on (abstract, §7.4, §7.5).
- **Utility cost.** The same control lowers baseline utility in the concrete planner mode, on single-query AgentDojo, from 53.0 to 29.0 per cent on AgentDojo and from 62.5 to 35.3 per cent on AgentDojo-MQ (concrete mode in both). About 45 per cent of the concrete IFC trials in AgentDojo-MQ end as `ifc_failed`, the plan rejected by the check (§1, §7.5, Table 1, Table 2). The authors name the cause: legitimate workflows use externally sourced, low-integrity data in higher-integrity actions, and a Biba-style rule rejects that unless trust is established explicitly (§1, the limitations section).
- **Abstract mode.** On single-query AgentDojo, a mode in which the planner never sees tool metadata reaches 14.1 per cent baseline utility without the control and 6.7 per cent with it; about three quarters of abstract trials end at tool mapping, before any control can act (Table 1, §7.5).

## How

AgentDojo v1.2.2 with all runs on `gpt-5.4-nano` at high reasoning effort for planning and for the quarantined model. AgentDojo-MQ turns the 97 user tasks into multi-turn episodes by hand-written dependency graphs, with the utterances produced by GPT-5.4 and then reviewed by hand. Four configurations (concrete or abstract planner, control on or off) plus one control that shows stored values to the planner (§7.1 to §7.3).

## Limits

The authors say:

- `tool_knowledge` is a weak probe of delayed attacks; their evaluation does not characterise cross-query attacks exhaustively (§7.5, the limitations section).
- The lattices, the per-tool policies and the binding of tools to implementations are set by the deployer and are part of the trusted computing base; a wrong policy rejects safe workflows or admits unsafe ones (§3, the limitations section).
- Jailbreaks and alignment failures independent of information flow, and side channels below the trusted computing base, are out of scope. The user's query is trusted (§3).
- AgentDojo-MQ is built from 97 tasks by hand and covers neither naturally occurring long sessions nor other planner models (the limitations section).

A careful reader adds, as inference:

- Attack success is at most 0.4 per cent in every single-query configuration and at most 0.6 per cent in every multi-query one, also with the control off (§7.4, §7.5). The headline zero is therefore a difference of a handful of runs. The authors call `tool_knowledge` a weak probe of the delayed-injection channel specifically; the stretch to the headline figure is ours. The result shows that the check rejects plans, not that it stops attacks the benchmark does not try.
- The 29.0 per cent is baseline utility with the check on, for one small model; the paper does not say what a stronger planner would do.
- Nothing is formally verified. The interpreter, the label rules and the policy files are ordinary software, and no proof of the label rules is claimed in the parts I read.
- A preprint, not peer-reviewed.

## Against the wiki

- [Information-flow control](https://silentzero.ooo/wiki/concepts/information-flow-control.html.md): **extends**. Another plan-first design, like CaMeL and [CaMeLoT, a static check of an agent's plan on top of CaMeL](https://silentzero.ooo/wiki/sources/2026-nikolaou-camelot-camel-orchestrated.html.md) (the source itself names other plan-first designs, §2), with a two-part label (confidentiality and integrity) and with labels that survive storage between queries.
- [Prompt injection](https://silentzero.ooo/wiki/concepts/prompt-injection.html.md): **extends**, with the caveat on the weak probe above. It adds the stored-payload route as an attack path and puts a figure on the usability price of strict integrity.
- [Defeating Prompt Injections by Design (CaMeL)](https://silentzero.ooo/wiki/sources/2025-debenedetti-defeating-prompt-injections.html.md): the paper's figure that CaMeL solves 77 per cent of tasks against 84 per cent undefended is a different benchmark setting; this source reports a larger loss with a smaller model, so the two are not comparable. Our reading: both show that strict enforcement costs completed tasks.
- [The broker](https://silentzero.ooo/wiki/design/broker.html.md): **extends**. See below.

## For Silent Zero

[The broker](https://silentzero.ooo/wiki/design/broker.html.md): no change of state. Our reading: the source is evidence for a point the broker page already raises, that where labels come from and who writes the tool policies is the trusted base of every such scheme; here the deployer writes them. It adds that a broker which keeps results between a user's requests needs labels on what it keeps. Nothing in Silent Zero is built.

## Related pages

- [The broker](https://silentzero.ooo/wiki/design/broker.html.md)
- [Information-flow control](https://silentzero.ooo/wiki/concepts/information-flow-control.html.md)
- [Prompt injection](https://silentzero.ooo/wiki/concepts/prompt-injection.html.md)
- [Defeating Prompt Injections by Design (CaMeL)](https://silentzero.ooo/wiki/sources/2025-debenedetti-defeating-prompt-injections.html.md)
- [CaMeLoT, a static check of an agent's plan on top of CaMeL](https://silentzero.ooo/wiki/sources/2026-nikolaou-camelot-camel-orchestrated.html.md)

## Related pages

- [The broker](https://silentzero.ooo/wiki/design/broker.html.md)
- [Information-flow control](https://silentzero.ooo/wiki/concepts/information-flow-control.html.md)
- [Prompt injection](https://silentzero.ooo/wiki/concepts/prompt-injection.html.md)
- [CaMeLoT, a static check of an agent's plan on top of CaMeL](https://silentzero.ooo/wiki/sources/2026-nikolaou-camelot-camel-orchestrated.html.md)
- [Defeating Prompt Injections by Design (CaMeL)](https://silentzero.ooo/wiki/sources/2025-debenedetti-defeating-prompt-injections.html.md)
