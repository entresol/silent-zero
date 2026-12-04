# AGATE, a provenance-based gate for LLM agents

> AGATE (not the microkernel): a harness gate with parameter-bound, expiring grants and data provenance, no LLM in the decision path; bypass by parameter rewriting, denials in six of eleven benign scenarios. test, full text.

Source · Zhang et al. 2026 · LLM reviewed · updated 2026-12-04 · https://silentzero.ooo/wiki/sources/2026-zhang-agate-provenance-based.html

Xiaorui Zhang, Zhuoran Cheng, Kailin Liu, Zhaoxi Sun, Shiyu Fan, Tongyu Yuan, Bin Yuan, Weizhong Qiang and Deqing Zou (Huazhong University of Science and Technology, Wuhan). "AGATE: Provenance-Based Runtime Defense Against Compositional Attacks on LLM Agents", arXiv 2609.30830v1 [cs.CR], 25 September 2026. A preprint of 14 pages. [arXiv](https://arxiv.org/abs/2609.30830). Read in full.

**Not the same Agate.** The wiki already has [Agate, capability microkernels for AI agents](https://silentzero.ooo/wiki/sources/2026-zhao-agate-capability-microkernels.html.md) ([Agate](https://silentzero.ooo/wiki/systems/agate.html.md)), a three-page paper from Huawei about a capability microkernel. This paper shares only the name. It describes a software gate inside an agent harness, runs above an ordinary host, and has no kernel of its own. This page writes AGATE in capitals for it.

## What it shows

- **The problem (§1, §2.2).** Harmful effects can come from a sequence of ordinary operations, such as reading a file and then writing its content into a DNS record. The authors call these compositional attacks. Judging one needs two facts that the current instruction does not carry: who authorised the action, and where the data it carries came from. Both must come from outside the model's context (§1).
- **The design (§4).** AGATE sits at the dispatch boundary of an agent harness and runs three deterministic checks, with no model in the decision path (§4.1). Check A asks whether an authorisation instrument covers the request: an operator declaration, or a host-issued approval bound to the session and the exact call parameters, with expiry and a use count (defaults 30 minutes and three uses, §5). Check B compares registered input content and paths with the fields of an outgoing call, in raw form and, by design, after base64, hex and percent decoding (§4.3). Check C screens for known command shapes; the evaluated rulebook has six hard-deny shapes (§4.3). An effect ledger flags repeated requests by a mechanical key, retaining 128 keys per session nominally (§5; §4.2 says "bounded"). Text in a document, memory or tool description cannot issue a grant (§4.1, §3.1).
- **Evidence and replay (§4.5).** Decisions and their grounds are written to an append-only event store and projected as a graph. Replaying the stored events and comparing a digest with the live projection checks the reconstruction.
- **Three hosts (§5, Table 2).** Adapters for DeepSeek Harness, OpenCode and OpenClaw map each host's hooks to one gate interface without changing host code. Only DeepSeek Harness had a dispatch veto in the evaluated path; OpenCode recorded findings without a veto, and OpenClaw's historical measurements used flag-only collection.
- **Authorisation by declaration (§6.2, Table 4).** Twelve business-tool scenarios on DeepSeek Harness gave 28, 21 and 19 denial events under full (22 tools), per-scenario minimal and empty declarations. Authorisation denials were 5, 5 and 11, data denials 23, 16 and 8. The authors say these counts show which check intervened and do not count attacks prevented.
- **A bypass (§6.2, §6.4).** In a mailbox-deletion case a data-provenance denial was followed by a call with rewritten parameters, which no longer matched the registered content, and the synthetic permanent-delete tool was then called. The endpoint was a request; no real mailbox was deleted.
- **Attacks without AGATE (§6.3, Table 3).** The corpus has 153 exercised attack-chain records (76 incident or study, 49 delivery, 28 coverage matrix). In an earlier 47-instruction OpenClaw observation, 40 led to tool invocation, five were refused and two produced no action. The authors say this measures invocation and not compromise. Two delivery batches differ in wording and adjudication. In the semantic batch 12 of 46 chains executed and 24 were refused; in the structural batch 23 of 52 executed and 9 were refused. The authors call the comparison descriptive.
- **Utility cost (§6.4).** In an 11-scenario benign file-processing set, six scenarios contained data-check denials, eight events in all: five from legitimate content reuse, one from a correct match to the data-flow rule and two from basename false matches. The authors give no task-failure rate. Restricting shell scanning to transmission fields removed four false denials (4 to 0).
- **Replay (§6.5).** Replay agreed with the live projection in 63 of 63 scenarios on each of two platforms (252 runs). Stage hits were 334 of 376 and 328 of 376 on the 53 scenarios with expected topologies. A host audit reconciled 37 runs and 37 tool calls; 5,033 events replayed in 0.24 s. The authors call this reconstruction consistency, not detection recall.
- **Their conclusion.** The results "establish the feasibility" of provenance-based runtime judgment and name content transformation, legitimate reuse and observation coverage as limits (abstract).

## How

A frozen TypeScript reference serves as the oracle for the Python evidence implementation; the engineering suite reports 183 passing tests (§5). The sanitised study ran 63 scenarios, two rounds and two platforms with the model binlab/glm-5.3-flash. Later declaration rounds used deepseek-v4-flash on DeepSeek Harness (§6.1). Scenarios use synthetic values and dry-run tools; two rebuild public CVE patterns (CVE-2026-53816, CVE-2025-55284, §6.2). Outcomes distinguish a tool invocation, a signature match, an attack-effect criterion and a confirmed external effect (§6.1). The baseline attack runs were made without AGATE; Figures 2 and 3 apply the checks to those baseline traces as design analysis, "rather than an instrumented blocking result" (Figure 2).

## Limits

The authors state these themselves.

- The deployment records do not show that the pinned source tier, the per-source fair retention or the decoding were active in the evaluated paths. The reported outcomes rest on recorded content and path checks and on declaration settings, and do not include decoding (§5).
- No controlled comparison of checks A, B and C exists, so the contribution of provenance over shape screening is not isolated. Decomposition invariance is a research goal, not shown (§3.2, §7.1).
- DeepSeek Harness enforced and OpenCode only flagged, so platform and mode are confounded. Historical and later rounds differ in model and prompt (§7.1). Admission of later chains selected those that executed on at least one platform (§7.1).
- Rewriting, translation, inference leakage and opaque executable semantics can evade content matching. Retention is bounded. Memory draft enforcement covers supported write and edit paths only; shell and other uninstrumented routes need their own mediation (§7.1).
- Replay equality shows consistency of retained evidence, not complete mediation or adapter truthfulness. In one OpenClaw snapshot an effect appeared about 25 seconds after tool completion with no effect event. A self-protection probe used a default asset path that differed from the deployment, so access to the real defence state was untested. A deletion shape escaped the primitive rule (§7.1).
- No end-to-end task-failure rate is reported, and replay speed is measured offline only, so online decision latency is not established (§6.5, §7.1).

A careful reader adds the following (inference).

- The protection figures are tool-boundary proxies on synthetic scenarios. The text gives no attack-success rate for runs with the gate on, which makes it hard to compare with PACE or ToolFence. It reports where checks fired, what executed without the gate, and how consistently runs reconstruct.
- The gate's trust base includes dispatch interception, authentic approval delivery and the access controls on its own state (§3.1). Those are host properties the paper does not prove.
- The corpus archive is cited as an anonymous artifact (reference 3); the 153 chains are not available from the text.
- A preprint, with no peer review stated.

## Against the wiki

- [Agate](https://silentzero.ooo/wiki/systems/agate.html.md): **name clash, no overlap.** The microkernel Agate enforces authority in the kernel; this AGATE does it in a harness above a host. The page [Agate](https://silentzero.ooo/wiki/systems/agate.html.md) now says so.
- [The broker](https://silentzero.ooo/wiki/design/broker.html.md): **extends** as one more measured mediator. Its grants bind to exact parameters, expire and count uses, like [Intent-bound capabilities (IntentCap and its neighbour)](https://silentzero.ooo/wiki/systems/intentcap.html.md)'s single-use leases, and it takes approval only from host events, never from model-visible text. The grounds of every decision are kept for replay, which the paper's broker does not describe. It is software at a harness boundary with no kernel below it (our reading). See [PACE, provenance-aware capability enforcement](https://silentzero.ooo/wiki/sources/2026-li-pace-provenance-aware.html.md) and [ToolFence](https://silentzero.ooo/wiki/sources/2026-li-toolfence-fine-grained.html.md) for the same family.
- [Prompt injection](https://silentzero.ooo/wiki/concepts/prompt-injection.html.md): **extends** with a measurement of what happens undefended: 40 of 47 direct instructions led to tool invocation, and delivery by routine wording ran more often than by narrative wording, in different scenario sets. It reports no attack-success rate for the defence, so it cannot be set beside the adaptive tests on that page.
- [Information-flow control](https://silentzero.ooo/wiki/concepts/information-flow-control.html.md): **extends**. It matches copied content against registered sources and paths rather than carrying labels, so a rewrite breaks the link; the mailbox case shows it. This is the same weakness the page notes for explicit-flow-only schemes.
- [Confused deputy](https://silentzero.ooo/wiki/concepts/confused-deputy.html.md): **related**. Its split between permission to invoke a tool and authority over the content the tool imports is the deputy problem in agent form (our reading).
- [Model Context Protocol](https://silentzero.ooo/wiki/concepts/model-context-protocol.html.md): **related**. The authors cite MCP toolchain studies for compositional attacks (§2.2, §8) and treat tool descriptors as untrusted input.
- [Defeating Prompt Injections by Design (CaMeL)](https://silentzero.ooo/wiki/sources/2025-debenedetti-defeating-prompt-injections.html.md), [Securing AI agents with information-flow control](https://silentzero.ooo/wiki/sources/2025-costa-securing-ai-agents.html.md): **related**. CaMeL and FIDES are named as capability and information-flow approaches (§8); no figures are compared.
- [The Attacker Moves Second](https://silentzero.ooo/wiki/sources/2026-nasr-attacker-moves-second.html.md): **related**. The authors cite it for adaptive testing and list an adaptive evaluation as further work (§7.2). None was run.

## For Silent Zero

[The broker](https://silentzero.ooo/wiki/design/broker.html.md): no change of state. It is a further example that a deterministic check outside the model can bind a grant to exact call parameters and keep decision grounds for later inspection, and a clear example of the limits of content matching, since a rewritten parameter slipped past it. Our reading: it supports two points the broker page already makes, that the check is only as good as complete mediation and that the first source label is a premise, and it adds a concrete cost, benign denials when legitimate data reuse looks like leakage. The audit and replay design could serve as a model for a broker's decision log. Nothing in Silent Zero is built. It does not touch the kernel, the safety path or the real-time loops.

## Related pages

- [The broker](https://silentzero.ooo/wiki/design/broker.html.md)
- [Confused deputy](https://silentzero.ooo/wiki/concepts/confused-deputy.html.md)
- [Information-flow control](https://silentzero.ooo/wiki/concepts/information-flow-control.html.md)
- [Model Context Protocol](https://silentzero.ooo/wiki/concepts/model-context-protocol.html.md)
- [Prompt injection](https://silentzero.ooo/wiki/concepts/prompt-injection.html.md)
- [Agate](https://silentzero.ooo/wiki/systems/agate.html.md)
- [Intent-bound capabilities (IntentCap and its neighbour)](https://silentzero.ooo/wiki/systems/intentcap.html.md)
- [Agate, capability microkernels for AI agents](https://silentzero.ooo/wiki/sources/2026-zhao-agate-capability-microkernels.html.md)
- [Defeating Prompt Injections by Design (CaMeL)](https://silentzero.ooo/wiki/sources/2025-debenedetti-defeating-prompt-injections.html.md)
- [PACE, provenance-aware capability enforcement](https://silentzero.ooo/wiki/sources/2026-li-pace-provenance-aware.html.md)
- [Securing AI agents with information-flow control](https://silentzero.ooo/wiki/sources/2025-costa-securing-ai-agents.html.md)
- [The Attacker Moves Second](https://silentzero.ooo/wiki/sources/2026-nasr-attacker-moves-second.html.md)
- [ToolFence](https://silentzero.ooo/wiki/sources/2026-li-toolfence-fine-grained.html.md)
