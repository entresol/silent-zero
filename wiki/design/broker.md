---
type: design
status: drafted
sources: [1988-hardy-confused-deputy-or, 2006-miller-robust-composition-towards, 2018-klein-formally-verified-software, nd-sel4-verified-configurations, nd-sel4-microkit-user-manual, 2026-nasr-attacker-moves-second, 2025-debenedetti-defeating-prompt-injections, 2026-heiser-mcs-safety-os, 2026-sel4-functional-correctness-proof, 2025-costa-securing-ai-agents, 2026-wu-mosaic-knowledge-guided, 2026-peters-gill-can-camels, 2026-chinaei-causality-laundering-denial, 2023-greshake-not-what-you, 2026-zheng-llm-agent-capabilities, 2026-nikolaou-camelot-camel-orchestrated, 2026-red-hat-beyond-container-boundaries, 2026-li-toolfence-fine-grained, 2026-goo-resource-not-list, 2026-tran-truong-delegateguard-purpose-bound]
glossary: Capability broker
abbr: Broker
updated: 2026-12-28
---

# The broker

The only component in zOS that hands out authority. An agent can ask for anything; what it gets is a capability that is attenuated, time-limited and revocable. The broker also words every request a human sees, so the agent never does. It runs isolated and still belongs to the trusted base, because its decisions are the guarantee. It will be *tested* first, with *proven* as the target (paper, Section 3).

Authority runs through the broker, and motion runs through the safety controller (paper, Section 3). The broker therefore decides what an agent may do, and the loop has the last word on what moves; see [[safety-path]]. How others do the broker's job is on [[agent-authority-designs]].

## What runs today

A first, small broker runs in the slice, the smallest form of the paper's claim, in the QEMU emulator ([slice/README.md](https://github.com/entresol/silent-zero/blob/main/slice/README.md)). It covers one kind of authority, a lease on one simulated joint.

- **It grants and narrows.** The agent asks for a range, a speed and a duration, and the broker cuts each of them down to its own compiled policy. A new lease ends the one before it.
- **It does not enforce.** The broker is not on the command path. The control loop checks every setpoint against the lease and against a fixed safety envelope.
- **A lease lapses by itself.** The loop compares the lease's end with its own clock, so by design a crashed or slow broker cannot extend authority.
- **It handles the agent's faults.** When the agent faults, the broker stops it.

The README reports that the scenarios passed on the release kernel. In one of them the broker grants more than the envelope allows, and the envelope still holds. With the expiry check removed, the invariant broke after the lease had ended, as the test expects. Nothing about this configuration is proven.

Much of the job in the next section is not in the slice. It has no tools, recipients or data to bind a grant to, no request a person approves, and no revocation by an operator; the only revocation is the agent giving its lease back. A broker that publishes wrong ids or end times, one that stalls or crashes, and an agent that floods it with requests are not tested.

## What it must do

- Bind each permitted action to recipients, data and parameters, enforce that at every tool call, and define revocation for actions under way (paper, Section 5).
- Word approval requests in a form the agent cannot imitate (paper, Section 5).
- Our reading: grant the least authority that serves a person's intent, and never decide on the strength of a model's judgement of untrusted text.

## What exists, and what kind of evidence it is

The table holds the evidence the broker's design rests on. Results of single published designs are on [[agent-authority-designs]].

| Claim | State | Evidence | Source |
| --- | --- | --- | --- |
| Passing names lets a deputy misuse another's authority; passing capabilities prevents it | established since 1988 | argument from practice | [[1988-hardy-confused-deputy-or]] |
| Attenuation and revocation built from small forwarding programs (caretaker, membrane) | established patterns | design, informal argument | [[2006-miller-robust-composition-towards]] |
| Kernel-level authority confinement and integrity | proven for seL4's verified configurations without MCS; not stated for MCS, which Microkit always uses | proof | [[2018-klein-formally-verified-software]], [[nd-sel4-verified-configurations]], [[nd-sel4-microkit-user-manual]] |
| Heuristic and model-based defences fail against adaptive attackers | 12 of 12 broken fully or substantially, most above 90 % | test | [[2026-nasr-attacker-moves-second]] |
| Capability and policy checks around the model stop known injection attacks | 0 successful attacks within the threat model on AgentDojo; 77 % utility vs 84 % | guarantee by construction under an unverified interpreter; tested with static attacks only | [[2025-debenedetti-defeating-prompt-injections]] |
| A passive server runs on its caller's budget | in seL4 MCS and Microkit | design; MCS functional-correctness proof on RISC-V | [[2026-heiser-mcs-safety-os]], [[nd-sel4-microkit-user-manual]], [[2026-sel4-functional-correctness-proof]] |
| Information-flow labels keep untrusted data from choosing consequential tool calls (FIDES) | no AgentDojo attack counted against its policies succeeded; explicit flows only | noninterference for integrity stated as a proposition without proof; unverified planner; static attacks | [[2025-costa-securing-ai-agents]] |
| Defences over tool calls (Progent, CaMeL) stop attacks made of composed benign commands that share OS state | no: both left the success rate at 96.63 % in the authors' setup on Claude Code | test; one agent (Claude Code), authors' own policies, CaMeL as an adapted trace monitor, 101 constructed exploit paths, preprint | [[2026-wu-mosaic-knowledge-guided]] |
| CaMeL's plan integrity holds when agents call agents | no, not in general: untrusted data crossed the agent boundary in the instruction text and changed a child's plan; a protocol with a separate data channel (multi-CaMeL) removed the residual attacks | constructed counterexample and case analysis; 949 injected tasks per model on the authors' multi-agent benchmark, five models, trivial policy, preprint | [[2026-peters-gill-can-camels]] |
| A refusal reveals nothing the agent may not know | not shown; a preprint argues the opposite for tool-call monitors and proposes recording denials | argument and three constructed scenarios; single author, preprint | [[2026-chinaei-causality-laundering-denial]] |
| A proven broker | none in the sources | none | — |

## The paper and its sources

- Section 2.4 cites [[1988-hardy-confused-deputy-or]] for the confused deputy, [[2026-nasr-attacker-moves-second]] for the twelve broken defences and [[2006-miller-robust-composition-towards]] for passing authority as capabilities. All three confirmed; Nasr et al. say the defences were broken "either fully or substantially". The step from confused deputy to prompt injection is the paper's own analogy; [[2023-greshake-not-what-you]], cited for the phenomenon, confirms the phenomenon and does not use the term. Section 6 limits the analogy: capabilities bound how far a deceived agent reaches.
- Table 1 cites [[2025-debenedetti-defeating-prompt-injections]]: "77 % of tasks with provable security versus 84 % undefended". The figure is confirmed. Our reading: "provable" in CaMeL means a formally stated property that holds by construction under a correct interpreter and correct policies; nothing is formally proven, so "secure by design" would be the accurate wording. The same row names FIDES ([[2025-costa-securing-ai-agents]]), which enforces information flow rather than capabilities; the figures in the row are CaMeL's.
- Section 6 cites [[2025-costa-securing-ai-agents]] for adding information-flow control to capabilities. Confirmed for what information-flow control does; the pairing with capabilities is the paper's step. FIDES leaves implicit flows open, which fits the paper's point that data leaks through allowed channels. See [[information-flow-control]].

## Open

- Whether IntentCap's four-source rule can be written as a property to prove; its authors list adaptive attacks as future work ([[2026-zheng-llm-agent-capabilities]]).
- The integrity proof the broker relies on is not stated for MCS, and Microkit always uses MCS. Until it is, the kernel's guarantee under the broker is functional correctness only. See [[kernel]].
- CaMeL's policies are defined by its engine; users, tool providers or automatic derivation are envisaged later ([[2025-debenedetti-defeating-prompt-injections]], §5.2, §10). For zOS: who writes them, and from what?
- [[2026-nikolaou-camelot-camel-orchestrated]] adds a pre-execution model check of the plan (nuXmv, CTL) behind CaMeL's run-time checks; the rules are written by hand, and task rules are derived from the prompt via typed obligations. It reports no attack-success figures (preprint; coverage and agreement with CaMeL only).
- OpenShell lets the agent draft the rule it asks for; the paper has the broker word every request a person sees, so that the agent never does. What the four automatic checks guarantee, the source does not say ([[2026-red-hat-beyond-container-boundaries]]).
- Blocked calls go to a person, and too many approvals breed fatigue ([[2025-debenedetti-defeating-prompt-injections]], §9.2). In CaMeL's STRICT mode policies fired in about half the tasks run without attack, with wide differences between task suites (Appendix D). The paper adds that requests must be worded so the agent cannot imitate them, which needs a trusted path to a screen.
- When a task is to act on instructions found in data, isolating the planner alone cannot help; policies and capabilities must carry the load ([[2025-debenedetti-defeating-prompt-injections]], §6.4).
- Whether zOS agents may call other agents, and what the broker then sees of the instruction passed between them ([[2026-peters-gill-can-camels]]). The source covers trees of agents only.
- Sequences of individually allowed calls may add up to a harmful one, as return-oriented programming chains allowed code fragments ([[2025-debenedetti-defeating-prompt-injections]], §9.3). A 2026 preprint reports such chains through shared system state succeeding against deployed coding agents in the authors' constructed attacks ([[2026-wu-mosaic-knowledge-guided]]); whether zOS leaves an agent any such state is open.
- CaMeL leaks through loops and exceptions unless restricted, with a residual exception path; its authors do not exclude timing channels ([[2025-debenedetti-defeating-prompt-injections]], §7). In zOS the same holds one level down; see [[time-protection]].
- What the broker tells an agent when it refuses a request. A denial that names a cause or a category can disclose what the agent may not read ([[2026-chinaei-causality-laundering-denial]], §3); ToolFence returns an explicit denial with a diagnostic message by design ([[2026-li-toolfence-fine-grained]], §3.1). The paper is silent on it.
- Revoking authority over a lost connection fails unsafe; a grant should lapse by itself when the broker cannot reach it ([[2006-miller-robust-composition-towards]], §11.5.3).
- In Microkit a called server must finish in bounded time, unenforced ([[nd-sel4-microkit-user-manual]]); the broker has to meet that.
- How often the broker has to ask a person. Goo et al. argue that human attention should be a measured resource of the agent OS layer and name expiring delegation as a requirement ([[2026-goo-resource-not-list]], §3.2).
- What a granted channel can carry. DelegateGuard's authors prove that a monitor blind to content and volume permits some execution that delivers secret content through any sink that is both authorized and externally observable ([[2026-tran-truong-delegateguard-purpose-bound]], §5.6). Our reading: that includes a grant from the broker, and the paper's Section 6 points to [[information-flow-control]] for data that leaves through permitted channels.
