# The broker

> The only component that hands out authority: capability patterns, CaMeL and FIDES, why model-based defences fail, three agent-OS designs for the same job, CaMeL between agents; nothing proven yet; the industry’s agent sandboxes grant by resource; IntentCap and Agate are the nearest published neighbours; a budget for cumulative irreversible exposure.

Design · LLM reviewed · updated 2026-11-21 · 35 sources · https://silentzero.ooo/wiki/design/broker.html

The only component in Silent Zero that hands out authority. It grants capabilities that are attenuated, time-limited and revocable, and it words every request a human sees, so the agent never does. It runs isolated and still belongs to the trusted base, because its decisions are the guarantee. It will be *tested* first, with *proven* as the target (paper, Section 3).

## What it must do

- Bind each permitted action to recipients, data and parameters, enforce that at every tool call, and define revocation for actions under way (paper, Section 5).
- Word approval requests in a form the agent cannot imitate (paper, Section 5).
- Our reading: grant the least authority that serves a person's intent, and never decide on the strength of a model's judgement of untrusted text.

## What exists, and what kind of evidence it is

| Claim | State | Evidence | Source |
| --- | --- | --- | --- |
| Passing names lets a deputy misuse another's authority; passing capabilities prevents it | established since 1988 | argument from practice | [The Confused Deputy](https://silentzero.ooo/wiki/sources/1988-hardy-confused-deputy-or.html.md) |
| Attenuation and revocation built from small forwarding programs (caretaker, membrane) | established patterns | design, informal argument | [Robust Composition](https://silentzero.ooo/wiki/sources/2006-miller-robust-composition-towards.html.md) |
| Kernel-level authority confinement and integrity | proven for seL4's verified configurations without MCS; not stated for MCS, which Microkit always uses | proof | [Formally Verified Software in the Real World](https://silentzero.ooo/wiki/sources/2018-klein-formally-verified-software.html.md), [seL4 Foundation: Verified Configurations](https://silentzero.ooo/wiki/sources/nd-sel4-verified-configurations.html.md), [seL4 Microkit: User Manual, v2.3.0](https://silentzero.ooo/wiki/sources/nd-sel4-microkit-user-manual.html.md) |
| Heuristic and model-based defences fail against adaptive attackers | 12 of 12 broken fully or substantially, most above 90 % | test | [The Attacker Moves Second](https://silentzero.ooo/wiki/sources/2026-nasr-attacker-moves-second.html.md) |
| Capability and policy checks around the model stop known injection attacks | 0 successful attacks within the threat model on AgentDojo; 77 % utility vs 84 % | guarantee by construction under an unverified interpreter; tested with static attacks only | [Defeating Prompt Injections by Design (CaMeL)](https://silentzero.ooo/wiki/sources/2025-debenedetti-defeating-prompt-injections.html.md) |
| A passive server runs on its caller's budget | in seL4 MCS and Microkit | design; MCS functional-correctness proof on RISC-V | [MCS safety, an OS perspective](https://silentzero.ooo/wiki/sources/2026-heiser-mcs-safety-os.html.md), [seL4 Microkit: User Manual, v2.3.0](https://silentzero.ooo/wiki/sources/nd-sel4-microkit-user-manual.html.md), [MCS functional-correctness proof completed on RISC-V](https://silentzero.ooo/wiki/sources/2026-sel4-functional-correctness-proof.html.md) |
| Information-flow labels keep untrusted data from choosing consequential tool calls (FIDES) | no AgentDojo attack counted against its policies succeeded; explicit flows only | noninterference for integrity stated as a proposition without proof; unverified planner; static attacks | [Securing AI agents with information-flow control](https://silentzero.ooo/wiki/sources/2025-costa-securing-ai-agents.html.md) |
| Defences over tool calls (Progent, CaMeL) stop attacks made of composed benign commands that share OS state | no: both left the success rate at 96.63 % in the authors' setup on Claude Code | test; one agent (Claude Code), authors' own policies, CaMeL as an adapted trace monitor, 101 constructed exploit paths, preprint | [MOSAIC](https://silentzero.ooo/wiki/sources/2026-wu-mosaic-knowledge-guided.html.md) |
| CaMeL's plan integrity holds when agents call agents | no, not in general: untrusted data crossed the agent boundary in the instruction text and changed a child's plan; a protocol with a separate data channel (multi-CaMeL) removed the residual attacks | constructed counterexample and case analysis; 949 injected tasks per model on the authors' multi-agent benchmark, five models, trivial policy, preprint | [Can CaMeLs Talk?](https://silentzero.ooo/wiki/sources/2026-peters-gill-can-camels.html.md) |
| Binding each sensitive argument to where it may come from (the request, a named earlier tool) cuts hijacked arguments | 0.20 % attack success on AgentDojo with Qwen3-max (CaMeL 0.42 %), 0.90 % with GPT-4o, 0.80 % and 2.10 % for within-tool attacks; runtime 1.63 and 3.79 times the undefended agent; a model compiles the policy and judges grants | test; AgentDojo's fixed attacks, no formal guarantee, preprint | [ToolFence](https://silentzero.ooo/wiki/sources/2026-li-toolfence-fine-grained.html.md) |
| A refusal reveals nothing the agent may not know | not shown; a preprint argues the opposite for tool-call monitors and proposes recording denials | argument and three constructed scenarios; single author, preprint | [Causality laundering](https://silentzero.ooo/wiki/sources/2026-chinaei-causality-laundering-denial.html.md) |
| A deterministic gate holds against a hand-made adaptive attack | attack success 25.8 % undefended, 4.2 % defended, 2.6 % under the adaptive attack; utility 45.2 % to 27.1 % | one defence (Progent), whose model-based policy updater was the attack's target, one weak open model, one attack template; mean over three suites, one of which shows no attacks even undefended; preprint | [adaptive evaluation of out-of-band defenses](https://silentzero.ooo/wiki/sources/2026-narisetty-adaptive-evaluation-out.html.md) |
| PACE checks tool calls against a capability compiled from the authenticated request | tested, not proven: in its benchmarks the schemas and policy were developed by the authors from public interfaces, task formats and development tests, then frozen (E.2); in the evaluated configuration low-impact calls (rule R2) and declared repairs can pass without full authority checking (§4.2, C.6, D.6); request compilation, effect labels and complete mediation are premises it does not prove | benchmarks | [PACE, provenance-aware capability enforcement](https://silentzero.ooo/wiki/sources/2026-li-pace-provenance-aware.html.md), §4.1, E.2 |
| A sandbox for agents with default-deny outbound traffic, credential placeholders and a policy held outside the agent | shipped: OpenShell (Developer Preview), MXC (generally available as of 7 October 2026); grants by endpoint, binary, method, path or declared resource, none bound to the data of one call in the pages read | vendor posts; no proof or audit named | [NVIDIA: Overview of OpenShell](https://silentzero.ooo/wiki/sources/nd-nvidia-openshell-overview.html.md), [Kernel-level agent security in OpenShift AI 3.5](https://silentzero.ooo/wiki/sources/2026-red-hat-beyond-container-boundaries.html.md), [Execution Containers, policy-driven containment for AI agents](https://silentzero.ooo/wiki/sources/2026-microsoft-execution-containers-policy-driven.html.md) |
| Single-use grants composed from the task's intent, checked outside the model | prototype (IntentCap): 0 unsafe accepts in 3,746 replayed events; another paper only proposes it | preliminary test, vision paper | [agent capabilities should follow task intent (IntentCap)](https://silentzero.ooo/wiki/sources/2026-zheng-llm-agent-capabilities.html.md), [securing agentic AI with OS-level intent-driven capabilities](https://silentzero.ooo/wiki/sources/2026-lourenco-securing-agentic-ai.html.md) |
| A cap on the cumulative irreversible exposure of many agents | proposed; in a simulation per-effect gates overdrew by up to 48 times | simulation, design | [the irreversibility budget](https://silentzero.ooo/wiki/sources/2026-mohammadi-irreversibility-budget.html.md) |
| A proven broker | none in the sources | none | — |

## The paper and its sources

- Section 2.4 cites [The Confused Deputy](https://silentzero.ooo/wiki/sources/1988-hardy-confused-deputy-or.html.md) for the confused deputy, [The Attacker Moves Second](https://silentzero.ooo/wiki/sources/2026-nasr-attacker-moves-second.html.md) for the twelve broken defences and [Robust Composition](https://silentzero.ooo/wiki/sources/2006-miller-robust-composition-towards.html.md) for passing authority as capabilities. All three confirmed; Nasr et al. say the defences were broken "either fully or substantially". The step from confused deputy to prompt injection is the paper's own analogy; [Indirect prompt injection](https://silentzero.ooo/wiki/sources/2023-greshake-not-what-you.html.md), cited for the phenomenon, confirms the phenomenon and does not use the term. Section 6 limits the analogy: capabilities bound how far a deceived agent reaches.
- Table 1 cites [Defeating Prompt Injections by Design (CaMeL)](https://silentzero.ooo/wiki/sources/2025-debenedetti-defeating-prompt-injections.html.md): "77 % of tasks with provable security versus 84 % undefended". The figure is confirmed. Our reading: "provable" in CaMeL means a formally stated property that holds by construction under a correct interpreter and correct policies; nothing is formally proven, so "secure by design" would be the accurate wording. The same row names FIDES ([Securing AI agents with information-flow control](https://silentzero.ooo/wiki/sources/2025-costa-securing-ai-agents.html.md)), which enforces information flow rather than capabilities; the figures in the row are CaMeL's.
- Section 6 cites [Securing AI agents with information-flow control](https://silentzero.ooo/wiki/sources/2025-costa-securing-ai-agents.html.md) for adding information-flow control to capabilities. Confirmed for what information-flow control does; the pairing with capabilities is the paper's step. FIDES leaves implicit flows open, which fits the paper's point that data leaks through allowed channels. See [Information-flow control](https://silentzero.ooo/wiki/concepts/information-flow-control.html.md).

The IBM position paper lists tool mediation and identity as platform primitives, proposes classing calls as reversible, compensable or irreversible with stronger authorization for the last, and names fine-grained, context-dependent authorization as open. It specifies this for a cloud substrate, and nothing in it is verified ([Towards an Agent Operating System](https://silentzero.ooo/wiki/sources/2026-steinder-towards-agent-operating.html.md), §IV.D, §IV.H).

## Related

- [KataOS](https://silentzero.ooo/wiki/systems/kataos.html.md) put seL4 under machine-learning devices in 2022, with a dynamic root server rather than a static system ([Announcing KataOS and Sparrow](https://silentzero.ooo/wiki/sources/2022-google-announcing-kataos-sparrow.html.md)).
- [Cohesix](https://silentzero.ooo/wiki/systems/cohesix.html.md) is a neighbouring design on seL4: models and agents stay on the host, and target-side role, ticket, lifecycle and bounds checks decide what is accepted ([Cohesix, a research operating system for edge AI](https://silentzero.ooo/wiki/sources/2026-bower-cohesix-research-operating.html.md), landing page only).

- [AgentKernel](https://silentzero.ooo/wiki/sources/2026-zou-agentkernel-trust-native.html.md) is a design for the same job on a conventional host kernel: an external monitor outside the model, delegation that can only narrow a child's capabilities, and information-flow labels on memory. Its model-based classifier and eBPF enforcement rest on the host operating system, which the authors assume enforces them correctly, and they defer proofs of their invariants (design paper, partly read). Our reading: the host is not a verified kernel.
- [AgenticOS](https://silentzero.ooo/wiki/sources/2026-zhao-agenticos-intent-oriented.html.md) proposes the job as an intent filter: an agent declares a manifest, and only the semantic calls it names exist in its capsule, with capability tokens, label checks and a gateway that keeps credentials. It is a conceptual architecture with no implementation, and its kernel is assumed to be formally verifiable or intensively audited (design paper, read in full).
- [Agent libOS](https://silentzero.ooo/wiki/sources/2026-zhang-agent-libos-runtime.html.md) is a library above a conventional host that admits an operation only when a live process, a capability, the task ceiling, policy or a person's approval, a budget and a primitive all agree, and checks information flow separately, with a person's one-shot release for conditionally permitted high-sensitivity egress. Its own suites pass, on scripted plans and one model; the host, the Python interpreter and the storage are trusted (design paper with evaluation, read in full). See [Agent operating systems](https://silentzero.ooo/wiki/concepts/agent-operating-systems.html.md).
- [MCP-38](https://silentzero.ooo/wiki/sources/2026-shen-mcp-38-comprehensive.html.md) catalogues 38 threats to systems built on the Model Context Protocol, many of them ways in which text persuades a model, the rest classical flaws. Our reading: for the first kind the broker need not recognise the text, since it grants only declared authority, which limits reach but not leakage through allowed channels; the paper offers no evidence on that and the broker is not built.
- [Agent Operating Systems](https://silentzero.ooo/wiki/sources/2026-sharma-agent-operating-systems.html.md) proposes an agent operating system as a control plane over Linux or Windows: model output is a proposal, tool calls pass deny-by-default capability checks, and a registry admits tools found at run time. It is a design without implementation, measurements or proofs, and it names no real-time goal. It lists sequences of individually allowed actions as a gap: per-action enforcement is "necessary but not sufficient" and stateful evaluation may be needed (§8.2), which is the open question on sequences below.
- [the AOS reference architecture](https://silentzero.ooo/wiki/sources/2026-sharma-agent-operating-system.html.md), by the same authors, adds a reference architecture with two planes. Its delegation rule says a child grant may not exceed its parent's permissions, scope, budget or validity interval, and it says revocation of a disconnected task "may not be instantaneous". It names TLA+ checking of such rules as future work, none done; read in part (§12.6, §16.8).
- [MOSAIC](https://silentzero.ooo/wiki/sources/2026-wu-mosaic-knowledge-guided.html.md) measures attacks that carry no explicit malicious instruction: benign command-line steps that pass state to each other through files, environment and hooks. Progent and CaMeL, run as hooks over an agent's tool calls, left their success rate unchanged at 96.63 per cent in the authors' setup on Claude Code. They explain it by the state passing between commands and not through tool-call arguments (CaMeL ran there as an adapted trace monitor). Our reading: a broker that checks tool calls cannot be the whole guarantee; what the agent's domain shares with other components must be bounded below it, by the capabilities it holds. See [The static system](https://silentzero.ooo/wiki/design/static-system.html.md).
- [AgentOS](https://silentzero.ooo/wiki/sources/2026-liu-agentos-application-silos.html.md) is a vision paper for a personal agent OS with an "Agent Kernel" above a legacy kernel. Its security idea is a semantic firewall that checks intent and marks untrusted data as tainted; in the sections read it has no implementation and no capability mechanism. Our reading: another design in the line of [AgentKernel](https://silentzero.ooo/wiki/sources/2026-zou-agentkernel-trust-native.html.md) and [Agent Operating Systems](https://silentzero.ooo/wiki/sources/2026-sharma-agent-operating-systems.html.md), with checks on intent where the broker has checks on authority.
- [ToolFence](https://silentzero.ooo/wiki/sources/2026-li-toolfence-fine-grained.html.md) is a tool-layer monitor that binds each sensitive argument to a provenance, with a model writing the policy from the user's request and a model judge granting what it missed. Our reading: it comes close to the paper's wording on binding actions to recipients, data and parameters, with a model in the grant path, which differs from a broker whose decisions are the guarantee; the evidence is AgentDojo's fixed attacks.
- [Causality laundering](https://silentzero.ooo/wiki/sources/2026-chinaei-causality-laundering-denial.html.md) argues that denied calls leak, since an agent can infer from a refusal what exists and pass it on later. It is a single-author preprint with three constructed scenarios, and the paper does not say what the broker returns on a refusal. Our reading: an agent that holds no capability to an object has no name to probe, which would narrow the channel; this is design intent and not a result of the source.

- [Intent-bound capabilities (IntentCap and its neighbour)](https://silentzero.ooo/wiki/systems/intentcap.html.md) ([agent capabilities should follow task intent (IntentCap)](https://silentzero.ooo/wiki/sources/2026-zheng-llm-agent-capabilities.html.md)) comes closest to the broker's job: single-use, narrowing leases accepted by a checker outside the model, each field filled only by its owning source; tested on replayed events. [Agate](https://silentzero.ooo/wiki/systems/agate.html.md) pairs a capability microkernel with a userspace broker, unverified. [the irreversibility budget](https://silentzero.ooo/wiki/sources/2026-mohammadi-irreversibility-budget.html.md) adds a cap on the sum of what many agents may do, which the broker as the paper describes it does not have (our reading).
- [Can CaMeLs Talk?](https://silentzero.ooo/wiki/sources/2026-peters-gill-can-camels.html.md) shows that CaMeL's guarantee does not carry over when one agent calls another as a tool: the parent's instruction text can carry untrusted data into the child's planner. The authors fix it with a trusted message and a separate data channel, in trees of agents only. Our reading: the paper has several untrusted agents and does not discuss agents calling each other; if Silent Zero lets agents delegate, the instruction a delegating agent writes is a channel the broker would have to control.
- [PACE, provenance-aware capability enforcement](https://silentzero.ooo/wiki/sources/2026-li-pace-provenance-aware.html.md) checks each tool call against a capability compiled from the authenticated request, with a minimum cut over declared flow edges; it names request compilation, effect labels and complete mediation as premises it does not prove: a tested mediator, not a proven one.
- [CaMeLoT, a static check of an agent's plan on top of CaMeL](https://silentzero.ooo/wiki/sources/2026-nikolaou-camelot-camel-orchestrated.html.md) adds a static temporal check of CaMeL's plan before any tool runs.

- [OpenShell](https://silentzero.ooo/wiki/systems/openshell.html.md) and [Microsoft Execution Containers (MXC)](https://silentzero.ooo/wiki/systems/mxc.html.md) are the industry's sandboxes for agents. MXC says an agent "cannot be its own security authority" ([Execution Containers, policy-driven containment for AI agents](https://silentzero.ooo/wiki/sources/2026-microsoft-execution-containers-policy-driven.html.md)); OpenShell denies outbound traffic by default, resolves credential placeholders only at authorised endpoints ([NVIDIA: Overview of OpenShell](https://silentzero.ooo/wiki/sources/nd-nvidia-openshell-overview.html.md)) and lets the agent propose a rule that a person, or four automatic checks, approve ([Kernel-level agent security in OpenShift AI 3.5](https://silentzero.ooo/wiki/sources/2026-red-hat-beyond-container-boundaries.html.md)). Our reading: they cover part of what Section 6 says hardening leaves out, credentials and outbound traffic, by policy and without proof, and describe no per-call binding as in Section 5.

## Open

- Whether IntentCap's four-source rule can be written as a property to prove; its authors list adaptive attacks as future work ([agent capabilities should follow task intent (IntentCap)](https://silentzero.ooo/wiki/sources/2026-zheng-llm-agent-capabilities.html.md)).

- The integrity proof the broker relies on is not stated for MCS, and Microkit always uses MCS. Until it is, the kernel's guarantee under the broker is functional correctness only. See [The kernel](https://silentzero.ooo/wiki/design/kernel.html.md).
- CaMeL's policies are defined by its engine; users, tool providers or automatic derivation are envisaged later ([Defeating Prompt Injections by Design (CaMeL)](https://silentzero.ooo/wiki/sources/2025-debenedetti-defeating-prompt-injections.html.md), §5.2, §10). For Silent Zero: who writes them, and from what?
- [CaMeLoT, a static check of an agent's plan on top of CaMeL](https://silentzero.ooo/wiki/sources/2026-nikolaou-camelot-camel-orchestrated.html.md) adds a pre-execution model check of the plan (nuXmv, CTL) behind CaMeL's run-time checks; the rules are written by hand, and task rules are derived from the prompt via typed obligations. It reports no attack-success figures (preprint; coverage and agreement with CaMeL only).
- OpenShell lets the agent draft the rule it asks for; the paper has the broker word every request a person sees, so that the agent never does. What the four automatic checks guarantee, the source does not say ([Kernel-level agent security in OpenShift AI 3.5](https://silentzero.ooo/wiki/sources/2026-red-hat-beyond-container-boundaries.html.md)).
- Blocked calls go to a person, and too many approvals breed fatigue ([Defeating Prompt Injections by Design (CaMeL)](https://silentzero.ooo/wiki/sources/2025-debenedetti-defeating-prompt-injections.html.md), §9.2). In CaMeL's STRICT mode policies fired in about half the tasks run without attack, with wide differences between task suites (Appendix D). The paper adds that requests must be worded so the agent cannot imitate them, which needs a trusted path to a screen.
- When a task is to act on instructions found in data, isolating the planner alone cannot help; policies and capabilities must carry the load ([Defeating Prompt Injections by Design (CaMeL)](https://silentzero.ooo/wiki/sources/2025-debenedetti-defeating-prompt-injections.html.md), §6.4).
- Whether Silent Zero agents may call other agents, and what the broker then sees of the instruction passed between them ([Can CaMeLs Talk?](https://silentzero.ooo/wiki/sources/2026-peters-gill-can-camels.html.md)). The source covers trees of agents only.
- Sequences of individually allowed calls may add up to a harmful one, as return-oriented programming chains allowed code fragments ([Defeating Prompt Injections by Design (CaMeL)](https://silentzero.ooo/wiki/sources/2025-debenedetti-defeating-prompt-injections.html.md), §9.3). A 2026 preprint reports such chains through shared system state succeeding against deployed coding agents in the authors' constructed attacks ([MOSAIC](https://silentzero.ooo/wiki/sources/2026-wu-mosaic-knowledge-guided.html.md)); whether Silent Zero leaves an agent any such state is open.
- CaMeL leaks through loops and exceptions unless restricted, with a residual exception path; its authors do not exclude timing channels ([Defeating Prompt Injections by Design (CaMeL)](https://silentzero.ooo/wiki/sources/2025-debenedetti-defeating-prompt-injections.html.md), §7). In Silent Zero the same holds one level down; see [Time protection](https://silentzero.ooo/wiki/concepts/time-protection.html.md).
- What the broker tells an agent when it refuses a request. A denial that names a cause or a category can disclose what the agent may not read ([Causality laundering](https://silentzero.ooo/wiki/sources/2026-chinaei-causality-laundering-denial.html.md), §3); ToolFence returns an explicit denial with a diagnostic message by design ([ToolFence](https://silentzero.ooo/wiki/sources/2026-li-toolfence-fine-grained.html.md), §3.1). The paper is silent on it.
- Revoking authority over a lost connection fails unsafe; a grant should lapse by itself when the broker cannot reach it ([Robust Composition](https://silentzero.ooo/wiki/sources/2006-miller-robust-composition-towards.html.md), §11.5.3).
- In Microkit a called server must finish in bounded time, unenforced ([seL4 Microkit: User Manual, v2.3.0](https://silentzero.ooo/wiki/sources/nd-sel4-microkit-user-manual.html.md)); the broker has to meet that.

## Sources

- [adaptive evaluation of out-of-band defenses](https://silentzero.ooo/wiki/sources/2026-narisetty-adaptive-evaluation-out.html.md)
- [Agate, capability microkernels for AI agents](https://silentzero.ooo/wiki/sources/2026-zhao-agate-capability-microkernels.html.md)
- [agent capabilities should follow task intent (IntentCap)](https://silentzero.ooo/wiki/sources/2026-zheng-llm-agent-capabilities.html.md)
- [Agent libOS](https://silentzero.ooo/wiki/sources/2026-zhang-agent-libos-runtime.html.md)
- [Agent Operating Systems](https://silentzero.ooo/wiki/sources/2026-sharma-agent-operating-systems.html.md)
- [AgenticOS](https://silentzero.ooo/wiki/sources/2026-zhao-agenticos-intent-oriented.html.md)
- [AgentKernel](https://silentzero.ooo/wiki/sources/2026-zou-agentkernel-trust-native.html.md)
- [AgentOS](https://silentzero.ooo/wiki/sources/2026-liu-agentos-application-silos.html.md)
- [Announcing KataOS and Sparrow](https://silentzero.ooo/wiki/sources/2022-google-announcing-kataos-sparrow.html.md)
- [CaMeLoT, a static check of an agent's plan on top of CaMeL](https://silentzero.ooo/wiki/sources/2026-nikolaou-camelot-camel-orchestrated.html.md)
- [Can CaMeLs Talk?](https://silentzero.ooo/wiki/sources/2026-peters-gill-can-camels.html.md)
- [Causality laundering](https://silentzero.ooo/wiki/sources/2026-chinaei-causality-laundering-denial.html.md)
- [Cohesix, a research operating system for edge AI](https://silentzero.ooo/wiki/sources/2026-bower-cohesix-research-operating.html.md)
- [Defeating Prompt Injections by Design (CaMeL)](https://silentzero.ooo/wiki/sources/2025-debenedetti-defeating-prompt-injections.html.md)
- [Execution Containers, policy-driven containment for AI agents](https://silentzero.ooo/wiki/sources/2026-microsoft-execution-containers-policy-driven.html.md)
- [Formally Verified Software in the Real World](https://silentzero.ooo/wiki/sources/2018-klein-formally-verified-software.html.md)
- [Indirect prompt injection](https://silentzero.ooo/wiki/sources/2023-greshake-not-what-you.html.md)
- [Kernel-level agent security in OpenShift AI 3.5](https://silentzero.ooo/wiki/sources/2026-red-hat-beyond-container-boundaries.html.md)
- [MCP-38](https://silentzero.ooo/wiki/sources/2026-shen-mcp-38-comprehensive.html.md)
- [MCS functional-correctness proof completed on RISC-V](https://silentzero.ooo/wiki/sources/2026-sel4-functional-correctness-proof.html.md)
- [MCS safety, an OS perspective](https://silentzero.ooo/wiki/sources/2026-heiser-mcs-safety-os.html.md)
- [MOSAIC](https://silentzero.ooo/wiki/sources/2026-wu-mosaic-knowledge-guided.html.md)
- [NVIDIA: Overview of OpenShell](https://silentzero.ooo/wiki/sources/nd-nvidia-openshell-overview.html.md)
- [PACE, provenance-aware capability enforcement](https://silentzero.ooo/wiki/sources/2026-li-pace-provenance-aware.html.md)
- [Robust Composition](https://silentzero.ooo/wiki/sources/2006-miller-robust-composition-towards.html.md)
- [securing agentic AI with OS-level intent-driven capabilities](https://silentzero.ooo/wiki/sources/2026-lourenco-securing-agentic-ai.html.md)
- [Securing AI agents with information-flow control](https://silentzero.ooo/wiki/sources/2025-costa-securing-ai-agents.html.md)
- [seL4 Foundation: Verified Configurations](https://silentzero.ooo/wiki/sources/nd-sel4-verified-configurations.html.md)
- [seL4 Microkit: User Manual, v2.3.0](https://silentzero.ooo/wiki/sources/nd-sel4-microkit-user-manual.html.md)
- [the AOS reference architecture](https://silentzero.ooo/wiki/sources/2026-sharma-agent-operating-system.html.md)
- [The Attacker Moves Second](https://silentzero.ooo/wiki/sources/2026-nasr-attacker-moves-second.html.md)
- [The Confused Deputy](https://silentzero.ooo/wiki/sources/1988-hardy-confused-deputy-or.html.md)
- [the irreversibility budget](https://silentzero.ooo/wiki/sources/2026-mohammadi-irreversibility-budget.html.md)
- [ToolFence](https://silentzero.ooo/wiki/sources/2026-li-toolfence-fine-grained.html.md)
- [Towards an Agent Operating System](https://silentzero.ooo/wiki/sources/2026-steinder-towards-agent-operating.html.md)

## Related pages

- [Many robots](https://silentzero.ooo/wiki/design/many-robots.html.md)
- [The kernel](https://silentzero.ooo/wiki/design/kernel.html.md)
- [The static system](https://silentzero.ooo/wiki/design/static-system.html.md)
- [Agent operating systems](https://silentzero.ooo/wiki/concepts/agent-operating-systems.html.md)
- [Byzantine faults](https://silentzero.ooo/wiki/concepts/byzantine-faults.html.md)
- [Confused deputy](https://silentzero.ooo/wiki/concepts/confused-deputy.html.md)
- [Information-flow control](https://silentzero.ooo/wiki/concepts/information-flow-control.html.md)
- [Memory-safe code](https://silentzero.ooo/wiki/concepts/memory-safe-code.html.md)
- [Model Context Protocol](https://silentzero.ooo/wiki/concepts/model-context-protocol.html.md)
- [Multi-robot coordination](https://silentzero.ooo/wiki/concepts/multi-robot-coordination.html.md)
- [Object capabilities](https://silentzero.ooo/wiki/concepts/object-capabilities.html.md)
- [Prompt injection](https://silentzero.ooo/wiki/concepts/prompt-injection.html.md)
- [Proof automation](https://silentzero.ooo/wiki/concepts/proof-automation.html.md)
- [Reference monitor](https://silentzero.ooo/wiki/concepts/reference-monitor.html.md)
- [Time protection](https://silentzero.ooo/wiki/concepts/time-protection.html.md)
- [Agate](https://silentzero.ooo/wiki/systems/agate.html.md)
- [Cohesix](https://silentzero.ooo/wiki/systems/cohesix.html.md)
- [Intent-bound capabilities (IntentCap and its neighbour)](https://silentzero.ooo/wiki/systems/intentcap.html.md)
- [Isabelle](https://silentzero.ooo/wiki/systems/isabelle.html.md)
- [KataOS](https://silentzero.ooo/wiki/systems/kataos.html.md)
- [Landlock](https://silentzero.ooo/wiki/systems/landlock.html.md)
- [Microsoft Execution Containers (MXC)](https://silentzero.ooo/wiki/systems/mxc.html.md)
- [Model Hardware Standard](https://silentzero.ooo/wiki/systems/model-hardware-standard.html.md)
- [OpenShell](https://silentzero.ooo/wiki/systems/openshell.html.md)
- [Rattle](https://silentzero.ooo/wiki/systems/rattle.html.md)
- [ROS and ROS 2](https://silentzero.ooo/wiki/systems/ros.html.md)
- [Verus](https://silentzero.ooo/wiki/systems/verus.html.md)
- [a systematization of MCP security and safety](https://silentzero.ooo/wiki/sources/2025-gaire-systematization-knowledge-security.html.md)
- [AaOS](https://silentzero.ooo/wiki/sources/2026-huang-agent-runs-ring.html.md)
- [access control as verified parse constraints](https://silentzero.ooo/wiki/sources/2026-iammongkol-access-control-verified.html.md)
- [Aegis OS](https://silentzero.ooo/wiki/sources/2026-zhao-aegis-os-transactional.html.md)
- [AGATE, a provenance-based gate for LLM agents](https://silentzero.ooo/wiki/sources/2026-zhang-agate-provenance-based.html.md)
- [AgentCap, capability tokens at the tool boundary](https://silentzero.ooo/wiki/sources/2026-suresh-agentcap-capability-based.html.md)
- [AgentsOS](https://silentzero.ooo/wiki/sources/2026-qu-agentsos-bare-metal-rust.html.md)
- [Android permissions, user attention, comprehension and behavior](https://silentzero.ooo/wiki/sources/2012-felt-android-permissions-user.html.md)
- [Anthropic 2026c: Previewing the Model Hardware Standard](https://silentzero.ooo/wiki/sources/2026-anthropic-model-hardware-standard.html.md)
- [Arm and Anthropic join forces to connect AI agents to the physical world](https://silentzero.ooo/wiki/sources/2026-arm-anthropic-join-forces.html.md)
- [Arm: Device Connect](https://silentzero.ooo/wiki/sources/nd-arm-device-connect.html.md)
- [AutoReal, LLM-driven theorem proving on seL4](https://silentzero.ooo/wiki/sources/2026-unverified-autoreal-sel4-proof.html.md)
- [AutoRocq](https://silentzero.ooo/wiki/sources/2025-tu-agentic-verification-software.html.md)
- [breaking the protocol](https://silentzero.ooo/wiki/sources/2026-maloyan-breaking-protocol-security.html.md)
- [CARI: cross-boundary adversarial runtime injection in coding-agent workflows](https://silentzero.ooo/wiki/sources/2026-fu-cari-cross-boundary.html.md)
- [credible compilation against verification](https://silentzero.ooo/wiki/sources/2026-rinard-quantitative-comparison-credible.html.md)
- [DelegateGuard, purpose-bound capabilities for delegated agents](https://silentzero.ooo/wiki/sources/2026-tran-truong-delegateguard-purpose-bound.html.md)
- [donating the Model Context Protocol to the Agentic AI Foundation](https://silentzero.ooo/wiki/sources/2025-anthropic-donating-model-context.html.md)
- [Evolution Under Fire, evolving agent safety harnesses](https://silentzero.ooo/wiki/sources/2026-wang-evolution-under-fire.html.md)
- [GAAP, an execution environment that keeps private data from leaving without consent](https://silentzero.ooo/wiki/sources/2026-stanley-ai-agent-execution.html.md)
- [human attention in an agent OS layer](https://silentzero.ooo/wiki/sources/2026-goo-resource-not-list.html.md)
- [IntentOS, an agentic OS kernel](https://silentzero.ooo/wiki/sources/2026-wang-agentic-os-kernel.html.md)
- [Lamport, Shostak and Pease: The Byzantine Generals Problem (1982)](https://silentzero.ooo/wiki/sources/1982-lamport-byzantine-generals-problem.html.md)
- [LeftoverLocals](https://silentzero.ooo/wiki/sources/2024-trail-leftoverlocals-listening-llm.html.md)
- [Linux kernel documentation: Landlock](https://silentzero.ooo/wiki/sources/nd-linux-landlock-unprivileged-access.html.md)
- [MachCSL, the xv6 kernel proved on RISC-V with AI agents](https://silentzero.ooo/wiki/sources/2026-kaashoek-extending-concurrent-separation.html.md)
- [machine-generated proofs for a verified compiler](https://silentzero.ooo/wiki/sources/2026-paraskevopoulou-machine-generated-machine.html.md)
- [making the seL4 proofs LLM-safe](https://silentzero.ooo/wiki/sources/2026-klein-llm-safe-sel4.html.md)
- [MCP threat modelling and tool poisoning](https://silentzero.ooo/wiki/sources/2026-huang-model-context-protocol.html.md)
- [multi-link safety filtering for VLA policies](https://silentzero.ooo/wiki/sources/2026-agarwal-multi-link-safety.html.md)
- [Open Robotics (undated): RMF Core Overview, in "Programming Multiple Robots with ROS 2"](https://silentzero.ooo/wiki/sources/nd-osrf-rmf-core-overview.html.md)
- [prompt-injection defences against the agent's own model](https://silentzero.ooo/wiki/sources/2026-chaklosh-agents-model-attacker.html.md)
- [Quine](https://silentzero.ooo/wiki/sources/2026-ke-quine-realizing-llm.html.md)
- [ROSA, the Robot Operating System Agent](https://silentzero.ooo/wiki/sources/2024-royce-rosa-robot-agent.html.md)
- [ROSClaw](https://silentzero.ooo/wiki/sources/2026-cardenas-rosclaw-agentic-control.html.md)
- [SafeVLA-Bench, the gap between success and safety in VLA policies](https://silentzero.ooo/wiki/sources/2026-fan-safevla-bench.html.md)
- [Securing LLM agents needs intent-to-execution integrity](https://silentzero.ooo/wiki/sources/2026-qu-securing-llm-agents.html.md)
- [Silent failures in physical AI, a literature review of runtime action authorization](https://silentzero.ooo/wiki/sources/2026-unverified-silent-failures-physical.html.md)
- [SPA, plan-first information-flow control for agents that persist](https://silentzero.ooo/wiki/sources/2026-girrens-spa-securing-persistent.html.md)
- [Taming AI Agents with seL4](https://silentzero.ooo/wiki/sources/2026-alhindi-taming-ai-agents.html.md)
- [the (in)security of Secure ROS 2](https://silentzero.ooo/wiki/sources/2022-deng-insecurity-secure-ros2.html.md)
- [the AOS layer and control-plane specification](https://silentzero.ooo/wiki/sources/2026-sharma-agent-operating-system-layer.html.md)
- [the Axon compiler](https://silentzero.ooo/wiki/sources/2026-rinard-testing-credible-compilation.html.md)
- [the OWASP MCP Top 10](https://silentzero.ooo/wiki/sources/2026-owasp-owasp-mcp-top.html.md)
- [Three bugs in Anthropic's verified Rattle parser](https://silentzero.ooo/wiki/sources/2026-valauskas-bugs-verified-parser.html.md)
- [VDA 5050 version 2.1.0, the interface between AGVs and a master control](https://silentzero.ooo/wiki/sources/2025-vda-interface-communication-automated.html.md)
- [VDA 5050 version 3.0.1, the interface between mobile robots and a fleet control](https://silentzero.ooo/wiki/sources/2026-vda-interface-communication-mobile.html.md)
- [Windows platform security for AI agents](https://silentzero.ooo/wiki/sources/2026-microsoft-windows-platform-security-agents.html.md)
