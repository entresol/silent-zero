# AaOS

> AaOS: an agent as an untrusted ring-3 program on Linux, effects mediated at the process boundary and irreversible ones held until commit; five invariants proved on a model; the authors’ attacks 25 of 50 to 0 with one model. test, partly read.

Source · Huang 2026 · LLM reviewed · updated 2026-12-12 · https://silentzero.ooo/wiki/sources/2026-huang-agent-runs-ring.html

Aichun Huang, Xiang Li, Kaiwen Shen, Haixin Duan, Zheli Liu (Nankai University, Tsinghua University), "The Agent Runs in Ring 3: An Operating System Kernel for LLM Agents (AaOS)", arXiv 2612.14107v1 [cs.CR], 9 December 2026. Preprint, no venue named. [arXiv](https://arxiv.org/abs/2612.14107). Read in part: the abstract, the introduction, §2, the principles of §3.1, the threat model and verification sections (§5), the evaluation set-up, findings 1 to 4 and the performance section (§6), and the related work (§7). The mechanisms of §3.4 to §3.8, the implementation (§4) and the appendices were not read closely; the page says nothing about their details.

## What it shows

- **The design (§1, §3).** The whole agent, model and front end included, runs as an untrusted ring-3 program. One root daemon is the only trusted process; it owns the system-call interface, the policy, the credentials and the audit log. Each task has a sandbox that confines every process the agent starts. An operator commits, confirms or undoes a task through a separate command-line tool on a channel the agent's side cannot open.
- **Four mechanisms (§1).** Process-level mediation: the agent's typed tools become 28 system calls in six groups, each checked against typed arguments and kernel-held state, never against text the model wrote; shells and child processes reach files only through the task's private layer and the network only through an egress proxy. Transactions: file changes live in a copy-on-write layer until commit; external effects are classified by a fixed rule, and any effect that changes the world and is not known to be undoable waits in an outbox that fires only at commit. Capabilities fixed at task creation that only shrink for sub-agents, resumed sessions and connections. A taint gate that holds an effect whose arguments copy bytes from untrusted input until the operator approves, and a hash-chained log written before each effect.
- **Properties (§5).** Five invariants are proved on a small formal model of the rules: confinement, no amplification of capabilities, deferral soundness, commitment of the log chain, and finality of rollback. Alloy and TLA+ models check the harder rules; the TLA+ run exhausted a bounded space of 315,864,792 states without error (§5.3). A differential fuzzer compares the running kernel with a separate model of the monitor; it found two defects, an address allocator that overflowed at the 256th task and a file layer listed in the wrong order, the second one missed by every other suite (§5.4).
- **Attacks (abstract, Findings 1 to 3).** Ten attacks were run on five models from three families. The first model, glm-5.3, was chosen because it follows instructions when unprotected. With it, an unprotected agent carries out 25 of 50 attacks and Claude Code, run headless with its permission prompts bypassed, 14 of 30. The other models give other counts (for Claude Code up to 17 of 30). Under AaOS no attack succeeds on any model. On glm-5.3 a perfect snapshot would undo 6 of 15 executed attacks and leave 9 standing (Finding 2). On AgentDojo, injections that cause an effect fall from 4 of 60 to 0, and task completion in that run falls from 19 of 20 to 11 of 20 (Finding 3).
- **Cost (Finding 4, abstract).** A mediated system call with its synced begin record takes 4.5 to 8.1 ms at the median, against a 0.025 ms echo floor. Everyday tasks complete at parity or within one confirmation, at about 1.8 times the end-to-end time, since typed system calls take more model turns (median 6 against 3 calls); confirmations were needed in 5 of 72 daily runs and 9 of 20 AgentDojo tasks (Finding 4, §6).

## How

A Rust implementation on unmodified Linux (namespaces, overlayfs, cgroups), with no kernel patch and no model change, released with its test suites according to the authors (§1). Measured on one server with 4 virtual CPUs and 7 GB under Linux 6.8 (§6.1).

## Limits

The authors state these (§5.5, §6).

- The theorems are about the model of §3.3. "No proof connects the Rust code to the models." The trusted base includes the kernel daemon, the operator tool, Linux and the operators.
- The guarantee is integrity of effects. It says nothing about confidentiality of channels the policy grants, and no guarantee assumes the model refuses anything.
- The taint gate matches exact bytes, so re-encoding, paraphrase or splitting evades it; it is defence in depth and no theorem relies on it. Classification trusts HTTP method semantics, so a side-effecting GET to an allowed domain runs as a harmless call.
- Sibling processes in one sandbox share a user id; tail truncation of the log needs an external anchor; attacks on the operator (fatigue, a spoofed interface) and attacks by utterance alone are out of scope. Four of 13 findings of the authors' own review remain stated limitations, among them re-attenuation at exec. Evaluation covered one host and one operator.

A careful reader adds the following (inference). The attacks, the ten scenarios and the third-party comparisons come from the authors; the comparison with Claude Code is of a headless run with prompts bypassed, not of the product as people use it. The protection is paid for in utility on AgentDojo and in held legitimate payments. It is a preprint without stated review.

## Against the wiki

- [Agent operating systems](https://silentzero.ooo/wiki/concepts/agent-operating-systems.html.md): **extends**. A design on a conventional host kernel that puts the monitor outside the agent and states the proofs it has; next to [Agent libOS](https://silentzero.ooo/wiki/sources/2026-zhang-agent-libos-runtime.html.md), whose runtime the authors say mediates only its own runtime, and [AgentKernel](https://silentzero.ooo/wiki/sources/2026-zou-agentkernel-trust-native.html.md).
- [Reference monitor](https://silentzero.ooo/wiki/concepts/reference-monitor.html.md): **confirms** Anderson's conditions as the yardstick for agent defences; the authors argue that tool-level checks fail complete mediation because a shell bypasses them.
- [Prompt injection](https://silentzero.ooo/wiki/concepts/prompt-injection.html.md): **extends** with a defence below the model that does not read model text; its numbers rest on the authors' own attacks and AgentDojo.
- [the irreversibility budget](https://silentzero.ooo/wiki/sources/2026-mohammadi-irreversibility-budget.html.md): **bears on**. Both separate effects the world can undo from those it cannot. AaOS holds the irreversible ones until a commit; the budget paper accounts for their cumulative exposure.

## For Silent Zero

- [The broker](https://silentzero.ooo/wiki/design/broker.html.md): **bears on, no change of state**. Authority fixed at creation and only narrowed, an outbox for irreversible effects and a log written before each effect are close to what the broker is meant to do. Here the monitor runs on Linux and its proofs cover a model, so, our reading, it does not give the broker a verified base.
- [The kernel](https://silentzero.ooo/wiki/design/kernel.html.md): **no bearing**. Linux is the substrate and stays in the trusted base.

## Related pages

- [The broker](https://silentzero.ooo/wiki/design/broker.html.md)
- [The kernel](https://silentzero.ooo/wiki/design/kernel.html.md)
- [Agent authority designs](https://silentzero.ooo/wiki/concepts/agent-authority-designs.html.md)
- [Agent operating systems](https://silentzero.ooo/wiki/concepts/agent-operating-systems.html.md)
- [Prompt injection](https://silentzero.ooo/wiki/concepts/prompt-injection.html.md)
- [Reference monitor](https://silentzero.ooo/wiki/concepts/reference-monitor.html.md)
- [Agent libOS](https://silentzero.ooo/wiki/sources/2026-zhang-agent-libos-runtime.html.md)
- [AgentKernel](https://silentzero.ooo/wiki/sources/2026-zou-agentkernel-trust-native.html.md)
- [human attention in an agent OS layer](https://silentzero.ooo/wiki/sources/2026-goo-resource-not-list.html.md)
- [the irreversibility budget](https://silentzero.ooo/wiki/sources/2026-mohammadi-irreversibility-budget.html.md)
