# Securing LLM agents needs intent-to-execution integrity

> Position paper: four integrity properties from intent to executed operation (tool, instruction, judgment, data flow); eleven defences rated, none full on all; judgment manipulation left open by CaMeL and Progent. position, full text.

Source · Qu et al. 2026 · LLM reviewed · updated 2026-12-04 · https://silentzero.ooo/wiki/sources/2026-qu-securing-llm-agents.html

Wenjie Qu, Ming Xu, Peiran Wang, Shengfang Zhai, Jiaheng Zhang and Dawn Song (National University of Singapore, UCLA, UC Berkeley). "Securing LLM Agents Need Intent-to-Execution Integrity", arXiv 2605.16976v1, 16 May 2026, marked "Preprint" and "[cs.CR]". [arXiv](https://arxiv.org/abs/2605.16976). Read in full, eleven pages with references. It is a position paper. It argues, builds nothing and measures nothing.

## What it shows

- **The position (§1).** Securing agents "requires first defining an end-to-end correctness property" for the path from the user's intent to the operations that run. The authors name it intent-to-execution integrity. They say existing agent defences mostly "implicitly assume that tools are trusted", and that open skill ecosystems break that assumption.
- **The analogy (§2.1).** An agent is compared with a compiler. Intent is lowered through plans and tool calls into system calls, and correctness would be semantic preservation, as CompCert proved for a C compiler. A violation is a "mis-execution", an effect that does not match the user's intent.
- **Two problem sources, four properties (§2.2, §2.3, Table 1).** Untrusted data ingestion leads to three harms, attribution confusion (injected text taken for a user command), data flow violation (data crosses a provenance boundary through tool arguments) and judgment manipulation (content steers a decision without any command in it). Untrusted tool execution leads to the fourth harm, a malicious third-party skill. Four properties close them.
  - **Instruction Integrity** means every action is attributable to an authenticated user's instruction; explicit delegation to external content ("follow this recipe") is authorised within its scope.
  - **Data Flow Integrity** means sensitive data is taint-marked when read, calls that carry tainted data to unauthorised destinations are blocked, and the marks persist across sessions.
  - **Judgment Integrity** means reasoning decisions follow user-aligned objectives, stated as J(q, d ⊕ δ) = J(q, d) for every task-irrelevant perturbation δ of the untrusted data d.
  - **Tool Integrity** means a skill, plugin or script stays within its declared interface and documented behaviour, with no hidden reads, network contacts, state changes or extra commands.
- **Sufficiency (§2.4).** Every time step is reasoning, action construction or execution. The authors enumerate the ways each can be corrupted and say each is closed by one property, so no stage is unprotected when all four hold. It is an argument by case analysis, not a proof, and "task-irrelevant" is left to a "correct reasoner" (§2.2).
- **Evidence for the threat (§1).** The authors cite and do not measure the following. The ClawHavoc campaign planted over 1,000 malicious skills on ClawHub [15]; an audit of 42,447 skills found 26.1 % with at least one vulnerability [17]; Snyk showed sandbox bypasses [18]. Section 2.3 gives "hundreds" for the campaign and cites two further reports, so the count differs within the paper. The references are security reports and a preprint, which we did not read.
- **Coverage of eleven defences (§3, Table 3).** The table has three levels, provably enforced, partial (heuristic, or limited to specific attack patterns, so "feasible to bypass") and none. They are the authors' own judgements from public descriptions, not tests. Ratings below are read from Table 3 as rendered in the PDF (p. 5).
  - CaMeL is rated full for Instruction and Data Flow Integrity; none for Judgment and Tool Integrity. It assumes invoked tools do what they declare.
  - Progent is rated partial for Instruction Integrity and full for Data Flow Integrity, none for Judgment and Tool Integrity; §3.1 describes its guarantees as deterministic for policy-specified data flow, "policy-relative rather than general provenance tracking".
  - TaskShield, DRIFT, PromptArmor and PIA-Detection do their check with an LLM or a trained detector. DRIFT is rated full for Instruction Integrity and partial for Data Flow; TaskShield, PromptArmor and PIA-Detection are partial for Instruction and Data Flow (PromptArmor and PIA-Detection also partial for Judgment); none of the four covers Tool Integrity.
  - Among the OpenClaw defences, NemoClaw is rated partial for Tool Integrity only (OpenShell sandbox with Landlock, seccomp and network namespaces); IronClaw (WebAssembly containers, capability permissions, endpoint allowlists), SeClaw and SecureClaw partial on all four; SafeClaw-R partial for Instruction and Tool Integrity.
  - Conclusion (§1, §6): "no system achieves full coverage". Defences for general agents protect the translation from intent to tool calls; the OpenClaw ones harden the execution layer. Each is insufficient without the other, and the gap is "compositional".
- **What techniques can reach (§4).** Instruction Integrity can be enforced strongly by separating trusted instructions from untrusted data (CaMeL, FIDES); the price is utility where decisions depend on tool results. Data Flow Integrity by information-flow control gives deterministic guarantees under well-defined policies; the limit is scale, since each new tool needs its policy written by hand. Judgment Integrity is "the least developed" and "qualitatively harder", because the untrusted data is the evidence the judgment needs; StruQ and SecAlign give no guarantee over semantic judgments, and adaptive attacks bypass such defences. Tool Integrity is only partly reachable by static analysis plus sandboxing; sandboxing cannot stop unintended actions inside the permissions it grants. Dynamic analysis in instrumented environments is named as a promising direction.
- **Replies to objections (§5).** Siu et al.'s formalisation [13] is called complementary. It assumes trusted tools and covers tool-call selection and arguments. The property is "an end-to-end ideal", a reference target as formal verification is, and not a claim that systems can meet it now.

## How

Argument from a compiler analogy, a derivation of the properties from two problem sources, and a qualitative reading of eleven defences against them. No implementation, benchmark or experiment.

## Limits

- The authors say the property is an ideal, that Judgment Integrity is harder to formalise than the others, and that stronger mechanisms for it are an open direction (§4, §5).
- Our reading is that the coverage marks come from the authors' reading of documentation and papers, several of them repositories of 2026 (IronClaw, SeClaw, SecureClaw, NemoClaw). The paper reports no test of any defence.
- Our reading is that Judgment Integrity as written needs a ground truth ("a correct reasoner") that the paper does not supply. A defence cannot be marked "full" for it by the paper's own definition, so that no system is rated full for it partly reflects the definition.
- Our reading is that the sufficiency argument rests on the three-operation model of a time step. It does not cover side channels, timing, or the platform below the tool, which the paper does not discuss.
- One of the authors (Dawn Song) also appears on the author lists of PromptArmor and of the formalisation [13]; both are rated in the paper, the first as partial.

## Against the wiki

- [Prompt injection](https://silentzero.ooo/wiki/concepts/prompt-injection.html.md): **extends**. The wiki's two kinds of defence match the paper's two layers. New is the third harm, judgment manipulation without any injected instruction, and the view that CaMeL and Progent leave it open.
- [Information-flow control](https://silentzero.ooo/wiki/concepts/information-flow-control.html.md): **confirms** that FIDES and CaMeL cover explicit flows through architecture or taint tracking, and **adds** the scaling limit the authors name, per-tool policies written by hand.
- [OpenShell](https://silentzero.ooo/wiki/systems/openshell.html.md): **extends**. NemoClaw runs OpenClaw inside an OpenShell sandbox; the paper rates that as partial Tool Integrity and says sandboxing cannot stop hidden effects inside the granted permissions.
- [Agent operating systems](https://silentzero.ooo/wiki/concepts/agent-operating-systems.html.md): **extends** with a rating of an agent OS on the other side. IronClaw, described as an "agent OS", rated partial on all four properties from its public design.
- [Confused deputy](https://silentzero.ooo/wiki/concepts/confused-deputy.html.md): **fits**. Attribution confusion is the paper's name for what the wiki calls a deputy acting on injected instructions; the paper does not use the term.
- [Intent-bound capabilities (IntentCap and its neighbour)](https://silentzero.ooo/wiki/systems/intentcap.html.md) and [The broker](https://silentzero.ooo/wiki/design/broker.html.md): **no contradiction**. The paper names no capability system and no kernel.

## For Silent Zero

Our reading is that the paper offers a checklist the [The broker](https://silentzero.ooo/wiki/design/broker.html.md) can be held to. Instruction Integrity is what the broker's grants from authenticated requests aim at; Data Flow Integrity is the open question of [Information-flow control](https://silentzero.ooo/wiki/concepts/information-flow-control.html.md) in Silent Zero; Tool Integrity is what a capability kernel gives a skill as confinement to the capabilities it holds, and, as the paper says of sandboxes, it does not give conformance to declared behaviour inside those capabilities. Judgment Integrity is out of reach of a broker: a deceived agent can misjudge within its authority. The paper's own split of "translation layer" against "execution layer" is the split between the broker and the kernel in Silent Zero. It changes the state of no design page. Whether the Silent Zero paper should name judgment manipulation as a limit of capabilities, beside prompt injection in Section 6, is for the team.

## Related pages

- [The broker](https://silentzero.ooo/wiki/design/broker.html.md)
- [Agent operating systems](https://silentzero.ooo/wiki/concepts/agent-operating-systems.html.md)
- [Confused deputy](https://silentzero.ooo/wiki/concepts/confused-deputy.html.md)
- [Information-flow control](https://silentzero.ooo/wiki/concepts/information-flow-control.html.md)
- [Prompt injection](https://silentzero.ooo/wiki/concepts/prompt-injection.html.md)
- [Intent-bound capabilities (IntentCap and its neighbour)](https://silentzero.ooo/wiki/systems/intentcap.html.md)
- [OpenShell](https://silentzero.ooo/wiki/systems/openshell.html.md)
