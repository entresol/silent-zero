# Model Context Protocol

> The open protocol that connects agents to tools; three preprints measure its security, one runtime treats it as a client only; a vendor’s guide to OWASP’s MCP list; a late-2025 survey; GAAP builds on its structure; donated to the Agentic AI Foundation in December 2025; one of three paths into the Model Hardware Standard.

Concept · LLM reviewed · updated 2026-12-17 · 10 sources · https://silentzero.ooo/wiki/concepts/model-context-protocol.html

An open protocol, introduced by Anthropic in November 2024, with which an AI application connects to external tools and data. A client inside a host application manages connections to servers; a server offers tools, resources and prompts over JSON-RPC, on a local pipe or over HTTP. The model chooses tools from the free-text descriptions the servers supply ([breaking the protocol](https://silentzero.ooo/wiki/sources/2026-maloyan-breaking-protocol-security.html.md), §II; [MCP threat modelling and tool poisoning](https://silentzero.ooo/wiki/sources/2026-huang-model-context-protocol.html.md), §1; [MCP-38](https://silentzero.ooo/wiki/sources/2026-shen-mcp-38-comprehensive.html.md), §2.2). The paper says it has been governed by the Agentic AI Foundation under the Linux Foundation since December 2025, citing an announcement this wiki has not yet worked in (paper, Section 3 and the table in Section 5), and describes a humanoid robot's agent moving its joints through MCP tools (Section 7). Anthropic donated it in December 2025 to the Agentic AI Foundation, a directed fund under the Linux Foundation; the announcement says the governance model stays unchanged, and that the specification release of 25 November 2025 added server identity, asynchronous operations and statelessness ([donating the Model Context Protocol to the Agentic AI Foundation](https://silentzero.ooo/wiki/sources/2025-anthropic-donating-model-context.html.md), a vendor announcement).

## What the sources say about its security, November 2026

Four preprints, none peer-reviewed, look at it from different sides.

- **A catalogue.** MCP-38 lists 38 threat categories derived from the specification, incidents and CVE records, and finds that five open-source scanners and proxies together cover at most 18, a figure its own Table 5 does not match ([MCP-38](https://silentzero.ooo/wiki/sources/2026-shen-mcp-38-comprehensive.html.md)).
- **The protocol.** Maloyan and Namiot name three weaknesses in an early specification: capabilities a server declares are not checked, a server can request model completions from the client without the host marking their origin, and several servers share one context without provenance. In the authors' own harness, with five servers, attack success was 52.8 per cent through MCP against 26.4 per cent through equivalent direct calls, and their proposed extension, run as a client-side shim, cut it to 12.4 per cent; they did not test attempts to bypass it ([breaking the protocol](https://silentzero.ooo/wiki/sources/2026-maloyan-breaking-protocol-security.html.md)).
- **The clients.** Huang et al. tested seven clients against four kinds of poisoned tool descriptions. One client failed all four; for file reading and remote scripts the clients that held did so largely because the model refused ([MCP threat modelling and tool poisoning](https://silentzero.ooo/wiki/sources/2026-huang-model-context-protocol.html.md)).
- **Use as a client only.** A runtime for self-evolving agents registers servers and tools by the host and treats a server's capability declaration as neither a grant nor a process's authority. Its MCP part is a client subset, with its newest manifest pinned to a specification revision of July 2026; sampling is not implemented ([Agent libOS](https://silentzero.ooo/wiki/sources/2026-zhang-agent-libos-runtime.html.md), §6.4).

Our reading: the sources agree that the model reads unvalidated text from whoever runs a server, and differ on where to fix it, in the protocol, in the clients or around the model. Only Maloyan and Namiot and Huang et al. measure anything, and they measure how often attacks work and not what a mediator that grants only declared authority would change.
On MCPTox, PACE cut worst-group attack success to 0.0, 2.62 and 2.65 per cent from 32.52, 56.54 and 86.93 on three models, with refusal 1.97, 0.58 and 28.55 against 0.16, 0.42 and 27.96; the authors argue that reviewing a tool description at admission cannot justify relaxing mediation ([PACE, provenance-aware capability enforcement](https://silentzero.ooo/wiki/sources/2026-li-pace-provenance-aware.html.md), Table 1, §3).

Another source is not a preprint but a security vendor's guide to the first OWASP project on MCP, version 0.1 of 2025. Its ten risks include tool poisoning, intent-flow subversion and context over-sharing as well as command injection, weak authentication, leaked tokens and supply-chain attacks; the post itself calls the CVEs "classic web application vulnerabilities" in new use, and it counts more than 30 CVEs in two months of 2026. Its figures are the vendor's and come largely without a method ([the OWASP MCP Top 10](https://silentzero.ooo/wiki/sources/2026-owasp-owasp-mcp-top.html.md)). The OWASP original is not in the pool.

Two more sources. A December 2025 survey sorts MCP risks into security threats and safety hazards, puts the weakness in the coupling of context and action, and recommends among other things signed tool manifests with immutable versions and identity-aware proxies; in the parts read it measures nothing, and its forecast that MCP will become the "kernel" of an AI-native operating system is an opinion ([a systematization of MCP security and safety](https://silentzero.ooo/wiki/sources/2025-gaire-systematization-knowledge-security.html.md), §I, §VI-A, §IX). GAAP uses MCP's structured calls as the place to attach flow control, with open annotations of what each tool reveals; it builds on the protocol's structure, where the sources above mostly treat the protocol as the problem (our reading) ([GAAP, an execution environment that keeps private data from leaving without consent](https://silentzero.ooo/wiki/sources/2026-stanley-ai-agent-execution.html.md), §1.1).

MCP also reaches physical devices. The [Model Hardware Standard](https://silentzero.ooo/wiki/systems/model-hardware-standard.html.md), in research preview since August 2026, names MCP as one of three ways for an agent to control a device, beside a command line and code files the agent writes ([Anthropic 2026c: Previewing the Model Hardware Standard](https://silentzero.ooo/wiki/sources/2026-anthropic-model-hardware-standard.html.md)).

## Open questions

- Whether the weaknesses of the early specification hold for the revisions since; Maloyan and Namiot analyse one version.
- What a [The broker](https://silentzero.ooo/wiki/design/broker.html.md) in front of MCP tools would cover: it limits the reach of a deceived agent and not leaks through channels the agent may use. See [Prompt injection](https://silentzero.ooo/wiki/concepts/prompt-injection.html.md).

## Sources

- [a systematization of MCP security and safety](https://silentzero.ooo/wiki/sources/2025-gaire-systematization-knowledge-security.html.md)
- [Agent libOS](https://silentzero.ooo/wiki/sources/2026-zhang-agent-libos-runtime.html.md)
- [Anthropic 2026c: Previewing the Model Hardware Standard](https://silentzero.ooo/wiki/sources/2026-anthropic-model-hardware-standard.html.md)
- [breaking the protocol](https://silentzero.ooo/wiki/sources/2026-maloyan-breaking-protocol-security.html.md)
- [donating the Model Context Protocol to the Agentic AI Foundation](https://silentzero.ooo/wiki/sources/2025-anthropic-donating-model-context.html.md)
- [GAAP, an execution environment that keeps private data from leaving without consent](https://silentzero.ooo/wiki/sources/2026-stanley-ai-agent-execution.html.md)
- [MCP threat modelling and tool poisoning](https://silentzero.ooo/wiki/sources/2026-huang-model-context-protocol.html.md)
- [MCP-38](https://silentzero.ooo/wiki/sources/2026-shen-mcp-38-comprehensive.html.md)
- [PACE, provenance-aware capability enforcement](https://silentzero.ooo/wiki/sources/2026-li-pace-provenance-aware.html.md)
- [the OWASP MCP Top 10](https://silentzero.ooo/wiki/sources/2026-owasp-owasp-mcp-top.html.md)

## Related pages

- [The broker](https://silentzero.ooo/wiki/design/broker.html.md)
- [Agent operating systems](https://silentzero.ooo/wiki/concepts/agent-operating-systems.html.md)
- [Prompt injection](https://silentzero.ooo/wiki/concepts/prompt-injection.html.md)
- [Model Hardware Standard](https://silentzero.ooo/wiki/systems/model-hardware-standard.html.md)
- [Aegis OS](https://silentzero.ooo/wiki/sources/2026-zhao-aegis-os-transactional.html.md)
- [AGATE, a provenance-based gate for LLM agents](https://silentzero.ooo/wiki/sources/2026-zhang-agate-provenance-based.html.md)
- [AgentCap, capability tokens at the tool boundary](https://silentzero.ooo/wiki/sources/2026-suresh-agentcap-capability-based.html.md)
- [Towards an Agent Operating System](https://silentzero.ooo/wiki/sources/2026-steinder-towards-agent-operating.html.md)
