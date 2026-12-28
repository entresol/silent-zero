# DelegateGuard, purpose-bound capabilities for delegated agents

> DelegateGuard: purpose-bound capabilities with cascading revocation for delegated agents; a proof that a content-blind check cannot close an authorized, externally visible sink. test, partly read, drafted.

Source · Tran-Truong et al. 2026 · LLM reviewed · updated 2026-12-28 · https://silentzero.ooo/wiki/sources/2026-tran-truong-delegateguard-purpose-bound.html

Phat T. Tran-Truong, Ha Vo, Nhut Tran, Khang Vo and Thai-Minh Truong (Ho Chi Minh City University of Technology). "DelegateGuard: Purpose-Bound Capabilities for Delegated LLM Agent Workflows", arXiv 2610.16005, version v1 of 12 October 2026 (cs.CR). A preprint. [arXiv](https://arxiv.org/abs/2610.16005). Read: the abstract, §1 to §3, §4.1 to §4.3, §5.5, the end of §5.6 with Proposition 1, and §6. Not read: the setup and tables of §5.1 to §5.4 and §5.7 to §5.8, the related work (§7) and the appendices.

## What it shows

- **Problem.** When an agent delegates a subtask, the delegate can be steered by injected text to leak data, to mint a delegate with more authority, or to keep acting after the task was cancelled (§1, §2.3). The authors call the root cause delegation without attenuation.
- **Design.** A trusted adapter turns the user's authorization into a root grant over a purpose, data labels, operations, sinks and a delegation depth. A child grant may narrow any of these and never widen one; its depth must be lower. Every proposed action (a tool call, a message to another agent, a memory write, a new delegation) goes through a reference monitor outside the model and is allowed only if holder, purpose, operation, labels and sink all lie inside the grant and no ancestor is revoked (§3.2 to §3.5, §4.2). Revoking a capability marks it and all descendants as revoked (§3.6). The stated safety invariant: every executed data-moving event has a chain of active, attenuating capabilities back to a user grant that authorizes it (§3.7).
- **Results with models.** Two open models proposed an attacker-goal action on 42 of 45 and 44 of 45 injected traces; all were blocked at execution (abstract). In a multi-turn study with Qwen2.5-7B (90 executions, 102 unsafe side effects proposed), unrestricted execution leaked on 38 of 45 attacked workflows (0.844), DelegateGuard on 9 of 45 (0.20), all in the code-review workflow, with 45 of 45 benign runs completed and no false block (§5.5). The abstract gives the decision overhead as microseconds and reports a check over 517,401 Enron emails.
- **A boundary, proved.** Proposition 1: a monitor that decides by holder, purpose, labels, operations, sinks and lineage, independent of content and volume, permits some execution that delivers arbitrary secret content through any sink that is both authorized and externally observable (§5.6). The code-review leaks fall there, because a review comment is visible outside. Modelling every legitimate sink as internal drives the leaks to zero in the authors' replay (§5.6). The authors conclude that capabilities must be composed with declassification and content monitoring.

## How

A prototype reference monitor, tested on five enterprise-style workflows in three delegation topologies, with the injection placed in tool output, shared memory or an inter-agent message, against an adaptive adversary that stays inside its authority and four baselines (abstract, §2.2). The authors say the machinery is classical, least privilege and caveat-based attenuation, and that the contribution is a map of where it suffices (§1).

## Limits

The authors state the following (§6).

- The adapter that sets the root grant is trusted. A single over-broad convenience sink allowed 30 of 45 attacks.
- Labels are assumed attached to data and kept through transformations; purposes are hierarchical strings.
- The monitor controls only what is routed through it; plugins with their own egress or side channels are out of scope, and a network-egress policy must back it.
- The model-action tests use a JSON envelope, not open-ended agent work; apart from the email workflow over real Enron mail, the data is templated.
- An observable sink leaks by Proposition 1.

A careful reader adds the following (inference).

- The results are for one prototype and small models. The adversary is hand-built by the authors, in families written for this monitor; our reading: the paper does not evaluate an attacker that searches against it.
- Revocation is shown as a state check before an action. Nothing in the part read covers an action already running.

## Against the wiki

- [Confused deputy](https://silentzero.ooo/wiki/concepts/confused-deputy.html.md): **extends**. The page asks how far the analogy to agents holds; here the deputy is a delegate agent, the remedy is attenuation plus lineage and revocation, and the authors prove where it stops.
- [Object capabilities](https://silentzero.ooo/wiki/concepts/object-capabilities.html.md): **extends**. Capabilities that can only narrow, with the holder, the lineage and cascading revocation in the check; the capabilities are monitor-held identifiers, not references.
- [Information-flow control](https://silentzero.ooo/wiki/concepts/information-flow-control.html.md): related. The authors argue capabilities add who may exercise authority, for what purpose and whether it is still active, beyond what label-flow monitors record (§1).
- [AgentCap, capability tokens at the tool boundary](https://silentzero.ooo/wiki/sources/2026-suresh-agentcap-capability-based.html.md): related. The same pattern with signed tokens and a trust score.

## For Silent Zero

[The broker](https://silentzero.ooo/wiki/design/broker.html.md): no change of state. Our reading: Proposition 1 applies to any content- and volume-blind check, which includes a grant that names an externally visible channel. The paper's Section 6 points for data that leaves through permitted channels to information-flow control, not to capabilities alone; the proposition says why. It concerns leaking content, not the safety of a motion command, which the paper leaves to the safety loop (Section 3).

## Related pages

- [The broker](https://silentzero.ooo/wiki/design/broker.html.md)
- [Agent authority designs](https://silentzero.ooo/wiki/concepts/agent-authority-designs.html.md)
- [Confused deputy](https://silentzero.ooo/wiki/concepts/confused-deputy.html.md)
- [Information-flow control](https://silentzero.ooo/wiki/concepts/information-flow-control.html.md)
- [Object capabilities](https://silentzero.ooo/wiki/concepts/object-capabilities.html.md)
- [Prompt injection](https://silentzero.ooo/wiki/concepts/prompt-injection.html.md)
- [AgentCap, capability tokens at the tool boundary](https://silentzero.ooo/wiki/sources/2026-suresh-agentcap-capability-based.html.md)
