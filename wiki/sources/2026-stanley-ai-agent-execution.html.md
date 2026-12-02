# GAAP, an execution environment that keeps private data from leaving without consent

> GAAP: private-data taint, a persistent disclosure log and the user’s permissions; confidentiality only, blocked every attack of its own suite. test, partly read.

Source · Stanley et al. 2026 · LLM reviewed · updated 2026-12-02 · https://silentzero.ooo/wiki/sources/2026-stanley-ai-agent-execution.html

Robert Sorab Stanley, Avi Verma, Lillian Tsai, Konstantinos Kallas and Sam Kumar (University of California, Los Angeles; Google). "An AI Agent Execution Environment to Safeguard User Data", arXiv 2604.19657v3 [cs.CR], 24 September 2026 (v1 21 April). The system is called GAAP, Guaranteed Accounting for Agent Privacy. A preprint; the code is public. [arXiv](https://arxiv.org/abs/2604.19657). I read the abstract, introduction, related work, threat model, the disclosure-log section, the evaluation results and the conclusion; the interpreter's formal rules and the benchmark appendices only in outline. No claim below rests on those parts.

## What it shows

GAAP targets personal assistants that call tools through structured interfaces such as [Model Context Protocol](https://silentzero.ooo/wiki/concepts/model-context-protocol.html.md). It guards confidentiality of private user data only, in a setting where the model, the prompt and the external services may all be hostile (§1, §4).

- **The mechanism.** The agent writes a structured plan; GAAP's core runs it, taints every private data item with its name and checks each outgoing tool call against the user's permission rules (§1, §4, Figure 2). Tool semantics come from open annotations of MCP servers, which the authors propose to crowdsource and audit publicly (§1.1.1). Missing permissions are asked of the user and then remembered (§1.1.1, §4).
- **What goes beyond earlier work.** A private-data store whose item names serve as taint labels, filled only with the user's confirmation (§1.1.2). A persistent disclosure log, so that data once sent to a service is treated as possibly coming back in that service's answers, also in a later task (§1.1.3, §5.5). The log records only disclosures made through GAAP, so a manual upload is not logged; the authors say the core guarantee still holds, with less feedback to the user (§5.5). A selective disclosure step that lets a plan choose which intermediate results return to the agent, so multi-step tasks work without every result tainting the next one (§1.1.4).
- **The claim.** The guarantee is stated as deterministic: an adversary that controls the model's outputs and some external services learns no private data beyond what the user has permitted to be disclosed. The authors say it also covers leaks through a call being made or not made (§4, §5.1).
- **Evaluation.** In the authors' attack suite GAAP blocked every attack, while an LLM judge and Conseca (a policy generator) let some through, in particular when private data was hidden among intended calls (§6.2). On AgentDojo, GAAP's utility is similar to an undefended agent and higher than CaMeL's, run with GPT-5 because it did worse with the newer model; on AgentDyn it is about 10 per cent lower than undefended. The text says CaMeL reaches 0 per cent on AgentDyn according to that benchmark's authors and was not run there (§6.3). For AgentDojo and AgentDyn the user is assumed to approve every disclosure, because those benchmarks do not give disclosure rules (§6.3).

## How

About 6,200 lines of Python with SQLite databases; 3,300 more for the benchmark suite. GPT-5.6-Sol at high reasoning effort throughout, except CaMeL. Permission questions are answered from pre-defined rules, otherwise by hand (§6.1).

## Limits

The authors say:

- Only confidentiality, not integrity: control-flow integrity against untrusted data is left to other systems that GAAP could be combined with (§2).
- The user must keep private values out of the prompt; a scrubbing step is future work (§7).
- User questions are a burden; replacing them by an AI judgement would lose the deterministic guarantee. The disclosure log can grow arbitrarily large (§7); the user-request burden and token cost are discussed in §6.4.
- Token cost is higher; tuning is left to future work (§7).

A careful reader adds, as inference:

- The guarantee rests on the annotations being right, on the private-data store holding every item, and on the user's answers. A wrong annotation of what a tool reveals is a hole; the paper trusts open review for this.
- The word "deterministic" describes the enforcement, not a proof. No formal verification of GAAP is stated in the parts I read.
- The attack suite and the permission rules are the authors' own. On the two public benchmarks the rules were replaced by blanket approval, so those runs measure utility and not protection.
- A preprint, not peer-reviewed.

## Against the wiki

- [Information-flow control](https://silentzero.ooo/wiki/concepts/information-flow-control.html.md): **extends**. Taint follows individual data items instead of trust labels, and persists across tasks. It treats the model provider as just another outside party.
- [Model Context Protocol](https://silentzero.ooo/wiki/concepts/model-context-protocol.html.md): **extends**. It uses MCP's structured calls as the point where flow control can attach, and does not treat the protocol itself as a defence.
- [Prompt injection](https://silentzero.ooo/wiki/concepts/prompt-injection.html.md): **extends**; it answers prompt injection by not relying on any detection of it.
- [Defeating Prompt Injections by Design (CaMeL)](https://silentzero.ooo/wiki/sources/2025-debenedetti-defeating-prompt-injections.html.md): **related**. GAAP's comparison says CaMeL forbids iteration and so loses multi-step tasks; the CaMeL page is not changed.

## For Silent Zero

[The broker](https://silentzero.ooo/wiki/design/broker.html.md): no change of state. Our reading: GAAP is the closest existing design to the idea that a mediator, not the agent, decides what leaves; it differs from Silent Zero in running as ordinary Python above a normal host, and in covering confidentiality of data where Silent Zero's broker covers authority to act. Nothing in Silent Zero is built.

## Related pages

- [The broker](https://silentzero.ooo/wiki/design/broker.html.md)
- [Information-flow control](https://silentzero.ooo/wiki/concepts/information-flow-control.html.md)
- [Model Context Protocol](https://silentzero.ooo/wiki/concepts/model-context-protocol.html.md)
- [Prompt injection](https://silentzero.ooo/wiki/concepts/prompt-injection.html.md)
- [Defeating Prompt Injections by Design (CaMeL)](https://silentzero.ooo/wiki/sources/2025-debenedetti-defeating-prompt-injections.html.md)

## Related pages

- [The broker](https://silentzero.ooo/wiki/design/broker.html.md)
- [Information-flow control](https://silentzero.ooo/wiki/concepts/information-flow-control.html.md)
- [Model Context Protocol](https://silentzero.ooo/wiki/concepts/model-context-protocol.html.md)
- [Prompt injection](https://silentzero.ooo/wiki/concepts/prompt-injection.html.md)
- [Defeating Prompt Injections by Design (CaMeL)](https://silentzero.ooo/wiki/sources/2025-debenedetti-defeating-prompt-injections.html.md)
