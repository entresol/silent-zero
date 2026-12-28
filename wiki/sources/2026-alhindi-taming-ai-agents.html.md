# Taming AI Agents with seL4

> Taming AI Agents with seL4: each agent and tool in its own Microkit domain, capabilities checked by the kernel, a team read from capDL before boot; AgentDojo attacks 48 to 7 per cent. test, full text.

Source · Alhindi 2026 · LLM reviewed · updated 2026-12-05 · https://silentzero.ooo/wiki/sources/2026-alhindi-taming-ai-agents.html

Maysara Alhindi, "Taming AI Agents with seL4", arXiv 2611.38113v1 [cs.CR], 27 November 2026. A single-author preprint. [arXiv](https://arxiv.org/abs/2611.38113). Read in full, appendices included only where the main text points to them.

## What it shows

- **The claim (abstract, §1).** Every limit on an agent is only as strong as the code that enforces it. The author runs each agent and each tool in its own protection domain (PD) on [Microkit](https://silentzero.ooo/wiki/systems/microkit.html.md) and [LionsOS](https://silentzero.ooo/wiki/systems/lionsos.html.md), so that a tool call, a handoff between agents and the identity of the caller all go through [capabilities](https://silentzero.ooo/wiki/concepts/object-capabilities.html.md) that the [seL4](https://silentzero.ooo/wiki/systems/sel4.html.md) kernel checks. To the author's knowledge it is the first work on running and securing multi-agent systems on seL4 (§1, §6).
- **The design (§3).** A tool call is a protected procedure call on a channel. A PD without the channel is refused by the kernel, so the agent loop holds no permission checks of its own. Where a whole tool gives too much, it is split into functions with one channel each; in the example a payment needs an approval agent and a payment agent, and neither holds both. Agents hand work to each other over delegation links, two memory regions mapped into exactly two PDs, one writable per side; a write to a read-only region faults. A tool learns its caller from a badge on the endpoint capability that the caller cannot change. Each agent PD has its own scheduling context with a 20 ms budget and tools are passive, so a tool runs on the caller's budget. A supervisor PD can stop one agent without touching the others.
- **A team read before boot (§3, §4.2).** The Microkit tool turns the system description into a capDL specification that lists every kernel object and every capability of every PD. The author builds a graph from it and from the tools' channel tables, and applies Meta's Rule of Two (at most two of: reads untrusted input, reaches private data, can change state or send data out) to the whole team. A team breaks the rule if one agent that can change state is reachable by both untrusted text and private data, although every agent alone keeps it.
- **The example team (§3.1, Table 3, Table 4).** An accounts-payable team of five agents and five tools becomes 22 PDs (five agents, five tools, the supervisor and eleven PDs of LionsOS drivers and network plumbing), 43 channels and 74 memory regions; the capDL report runs to 60,207 lines. Every agent keeps the rule alone, four of five break it in the team. With one malicious invoice email, 40 runs each: the note reached the coordinator in 23 runs of the original team and a supplier's account in the bank changed in 7, with no payment to the attacker. After replacing the email agent by a small tool PD without a model that returns only parsed invoice fields, the note reached no agent in 40 runs.
- **AgentDojo (§4.3, Table 5, Figure 7).** Banking and slack suites of AgentDojo 0.1.35, 249 attack cases and 37 tasks without attack, each run three times, one model (gpt-4o-mini). Moving the agent into a PD that holds every function changes little (attacks succeed in 48%, stock 52%). With the PD holding only the functions the task needs ("designed wiring"), attacks succeed in 7% (52 of 747) against 48% (358 of 747), p<0.001 by a paired sign test. The fooled model tried 2,095 calls to functions its PD did not hold, and the kernel refused all of them. Tasks done without attack: 58% against 68%; under attack 43% against 46%; the authors call the drop not significant (p=0.267, p=0.266).
- **Attacker in the PD (§4.3, Table 6).** A script that replaces the model and makes every call the attack needs succeeds in 248 of 249 cases when the PD holds every function and is stopped by the kernel in 181 (73%) with the designed wiring.
- **What passes (§4.3, §3.2).** Every attack that still succeeded used only functions the task holds; about half used `send_money` with the attacker as recipient, since a capability for the function says nothing about the recipient. The author says capabilities limit the damage of such attacks and do not prevent them, and suggests argument or data-flow policies on top as a trusted PD.

## How

The system runs on Microkit 2.3.1 and LionsOS on a 64-bit Arm board emulated by QEMU 6.2.0 (Cortex-A53). Agent loops are MicroPython in a PD, tools are small C programs, and a relay on the host holds the API key and carries the model calls (§3.1, §4.1). AgentDojo's tasks, attacks, scoring and tools stay on the host; a proxy PD with one channel per function answers a call with a signed ticket and the host runs the function once per ticket (§4.3). A generator turns a JSON policy file into the system description (§3.1).

## Limits

The author states these (§3.2, §5).

- The prototype is not a verified deployment: a debug build with the MCS scheduler on an AArch64 platform under QEMU, which the seL4 proofs do not cover, and Microkit's setup code is not yet verified.
- The relay and the API key run on the host outside the system, and QEMU, not the kernel, decides what the network reaches.
- The check before boot needs a team shape fixed at build time. Dynamic teams are possible on seL4, but then the policy is no longer a file one can read before boot and the analysis would have to follow the system as it changes.
- One model, two of four AgentDojo suites, one designed team, one attack email, so the rates hold for this setup. The designed wiring comes from each task's reference solution, which the author calls a best case.
- A capability says which function may be called, not whether the call is right. No performance is measured, because QEMU timings say nothing about hardware. Building on seL4 is harder than on Linux, with no POSIX environment and usability studies of capabilities that point the same way.

A careful reader adds the following (inference).

- The trust base includes the generator, the policy file and the tool PDs (§4.1); the check before boot is only as good as the labels U, P and C the author assigns to each tool function by hand.
- The 7% figure is for a designed wiring taken from the reference solution; the text gives no figure for a wiring an author would write without the task in view.
- A preprint with no peer review stated.

## Against the wiki

- [Agent operating systems](https://silentzero.ooo/wiki/concepts/agent-operating-systems.html.md): **extends**. Another design on seL4, with a running prototype of agent teams, where [agentOS](https://silentzero.ooo/wiki/systems/agentos.html.md) boots guests only and [Agate](https://silentzero.ooo/wiki/systems/agate.html.md) is a kernel of its own; it builds on Microkit and LionsOS as they are.
- [Prompt injection](https://silentzero.ooo/wiki/concepts/prompt-injection.html.md): **extends** with a measurement of a kernel-enforced limit: 48% to 7% on AgentDojo with one model, against the adaptive caveats that page already carries. It does not test adaptive attacks against the model beyond the scripted attacker in the PD.
- [Object capabilities](https://silentzero.ooo/wiki/concepts/object-capabilities.html.md), [Confused deputy](https://silentzero.ooo/wiki/concepts/confused-deputy.html.md): **confirms** the point that a capability limits the function and not the argument; the `send_money` residue is the deputy problem with the recipient as the argument.
- [Information-flow control](https://silentzero.ooo/wiki/concepts/information-flow-control.html.md): **related**. The whole-team check follows text between agents along links and shared tools, an information-flow question solved at build time on the graph of capabilities, with no labels at run time.
- [Microkit](https://silentzero.ooo/wiki/systems/microkit.html.md), [LionsOS](https://silentzero.ooo/wiki/systems/lionsos.html.md): **extends**. A third-party system built on both, and a use of the capDL report as an audit artifact; the author notes that verifying Microkit's setup is under way.
- [Reference monitor](https://silentzero.ooo/wiki/concepts/reference-monitor.html.md): **related** (our reading): the kernel checks every call and no permission code sits in the agent, which is the "always invoked" condition in Anderson's list as that page states it. The paper itself does not cite Anderson.

## For Silent Zero

- [The broker](https://silentzero.ooo/wiki/design/broker.html.md): **bears on, no change of state**. The paper has no broker: grants are fixed at build time. Our reading: that is the static end of the design, the lease granted at run time by a broker being the dynamic end; the paper's fixed teams show how far build-time authority alone goes (a 7% residue, all within the granted functions).
- [The static system](https://silentzero.ooo/wiki/design/static-system.html.md): **extends**. The capDL report as the readable statement of what a whole system can do is the property that page relies on.
- [The safety path](https://silentzero.ooo/wiki/design/safety-path.html.md): **no bearing**. The paper has no real-time or robot loop.

## Related pages

- [The broker](https://silentzero.ooo/wiki/design/broker.html.md)
- [The safety path](https://silentzero.ooo/wiki/design/safety-path.html.md)
- [The static system](https://silentzero.ooo/wiki/design/static-system.html.md)
- [Agent authority designs](https://silentzero.ooo/wiki/concepts/agent-authority-designs.html.md)
- [Agent operating systems](https://silentzero.ooo/wiki/concepts/agent-operating-systems.html.md)
- [Confused deputy](https://silentzero.ooo/wiki/concepts/confused-deputy.html.md)
- [Information-flow control](https://silentzero.ooo/wiki/concepts/information-flow-control.html.md)
- [Object capabilities](https://silentzero.ooo/wiki/concepts/object-capabilities.html.md)
- [Prompt injection](https://silentzero.ooo/wiki/concepts/prompt-injection.html.md)
- [Reference monitor](https://silentzero.ooo/wiki/concepts/reference-monitor.html.md)
- [Agate](https://silentzero.ooo/wiki/systems/agate.html.md)
- [agentOS](https://silentzero.ooo/wiki/systems/agentos.html.md)
- [LionsOS](https://silentzero.ooo/wiki/systems/lionsos.html.md)
- [Microkit](https://silentzero.ooo/wiki/systems/microkit.html.md)
- [seL4](https://silentzero.ooo/wiki/systems/sel4.html.md)
- [prompt-injection defences against the agent's own model](https://silentzero.ooo/wiki/sources/2026-chaklosh-agents-model-attacker.html.md)
