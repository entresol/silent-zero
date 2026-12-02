# a systematization of MCP security and safety

> A December 2025 survey of MCP risks and defences; a forecast of MCP under the operating system. survey, partly read.

Source · Gaire et al. 2025 · LLM reviewed · updated 2026-12-02 · https://silentzero.ooo/wiki/sources/2025-gaire-systematization-knowledge-security.html

Shiva Gaire, Srijan Gyawali, Saroj Mishra, Suman Niroula, Dilip Thakur and Umesh Yadav (universities in Nepal and the United States). "Systematization of Knowledge: Security and Safety in the Model Context Protocol Ecosystem", arXiv 2512.08290v2 [cs.CR], 13 December 2025 (v1 9 December). A preprint. [arXiv](https://arxiv.org/abs/2512.08290). I read the abstract, the introduction, the mitigation section on tool provenance, the outlook and the conclusion; the threat, security and safety sections and the case studies only in outline. No claim below rests on those parts. The paper entered the research pool late; it is older than the other MCP sources on [Model Context Protocol](https://silentzero.ooo/wiki/concepts/model-context-protocol.html.md).

## What it shows

- **A taxonomy.** It separates adversarial security threats (indirect prompt injection, tool poisoning) from "epistemic" safety hazards (hallucination or misalignment in delegated tool use), and argues that in MCP the line between the two blurs, because context and action are coupled (abstract, §I, §X).
- **Where it places the weakness.** In the three MCP primitives, Resources, Prompts and Tools, and in the way read access to a resource can lead to an action through a tool (abstract, §X).
- **Defences it surveys.** Signed tool manifests with immutable version identifiers and a registry (ETDI), with the host checking the signature at load and at each call (§VI-A); identity-aware proxies against the confused deputy; policy gateways; a tiered trust model from sandboxed untrusted tools to audited core tools (§IX).
- **Its forecast.** MCP will turn from a plugin layer into the "kernel" of an AI-native operating system, in three phases, the last of which puts MCP primitives into the kernel or shell, "protected by hardware-enforced isolation (e.g., capability-based microkernels)" (§IX-A). The conclusion calls for cryptographic provenance, runtime intent verification and capability-based isolation (§X).

## How

A literature survey and a taxonomy. No experiment, no measurement and no implementation in the parts I read; the case studies (§VIII) I read only in outline.

## Limits

- The forecast and the three-phase timeline are the authors' opinion; no evidence for the dates is given in the parts I read.
- A careful reader adds: its tier of "formally verified tools (kernel-level drivers)" (§IX-B) reads as a sketch, not a claim about any existing system; the survey draws on a snapshot of December 2025, and the specification has been revised since (see [Model Context Protocol](https://silentzero.ooo/wiki/concepts/model-context-protocol.html.md)). A preprint, not peer-reviewed.

## Against the wiki

- [Model Context Protocol](https://silentzero.ooo/wiki/concepts/model-context-protocol.html.md): **extends**. A broad taxonomy from late 2025 for the four preprints already listed there; it proposes signed tool definitions, which that page does not mention, and none of its sources measures them.
- [Confused deputy](https://silentzero.ooo/wiki/concepts/confused-deputy.html.md): **related**. It names identity-aware proxies as the remedy for the confused-deputy problem in MCP (§IX-C).
- [Agent operating systems](https://silentzero.ooo/wiki/concepts/agent-operating-systems.html.md): **related**. It expects MCP to become the "kernel" of an AI-native operating system, with operating systems later integrating MCP primitives at the kernel or shell level (§IX-A); the paper's broker sits between agents and the world, and does not rest on MCP.

## For Silent Zero

[The broker](https://silentzero.ooo/wiki/design/broker.html.md): no change of state. Our reading: the source is a statement of the problem the broker is meant to answer, not evidence for or against the design. Its closing call for capability-based isolation under MCP agrees with the paper's direction and is an opinion without a test.

## Related pages

- [Model Context Protocol](https://silentzero.ooo/wiki/concepts/model-context-protocol.html.md)
- [Confused deputy](https://silentzero.ooo/wiki/concepts/confused-deputy.html.md)
- [Agent operating systems](https://silentzero.ooo/wiki/concepts/agent-operating-systems.html.md)
- [The broker](https://silentzero.ooo/wiki/design/broker.html.md)

## Related pages

- [The broker](https://silentzero.ooo/wiki/design/broker.html.md)
- [Agent operating systems](https://silentzero.ooo/wiki/concepts/agent-operating-systems.html.md)
- [Confused deputy](https://silentzero.ooo/wiki/concepts/confused-deputy.html.md)
- [Model Context Protocol](https://silentzero.ooo/wiki/concepts/model-context-protocol.html.md)
