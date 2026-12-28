# AgentCap, capability tokens at the tool boundary

> AgentCap: signed per-call capability tokens at the MCP boundary; attack success 0.00 % with GPT-5.4 on AgentDojo and InjecAgent against frozen policies, no adaptive attacker. test, partly read, drafted.

Source · Suresh and Gao 2026 · LLM reviewed · updated 2026-12-28 · https://silentzero.ooo/wiki/sources/2026-suresh-agentcap-capability-based.html

Aravinda Kashyap Kabbinamakki Suresh and Peng Gao (Virginia Tech). "AgentCap: Capability-Based Runtime Authorization for Secure LLM Agent Execution", arXiv 2611.00729, revision v2 of 3 December 2026 (cs.CR); the paper's page footer names the NeurIPS 2026 workshop "Agents in the Wild". A preprint. [arXiv](https://arxiv.org/abs/2611.00729). Read: everything to the end of §4 and the limitations (§6). Not read: the related work (§5) and the appendices; the policy grammar (A.1) and the sweep over trust settings (A.2) are known here only from the text that points to them.

## What it shows

- **Design.** A gate between the agent and its tools, as a wrapper for the Model Context Protocol. The agent declares an intent with each tool call; the gate checks it against a policy and, if every condition holds, issues a signed token bound to action, resource, intent, agent, session, lifetime and call budget. A separate gateway verifies the token before the call reaches the tool (§1, §3, Figure 1). Tokens are Ed25519-signed JWTs; before execution the gateway also checks expiry, revocation, remaining budget and the presenting agent (§3.1).
- **Issuance.** Seven conditions: the agent is not sandboxed, the tool is in the catalogue, protected arguments have acceptable provenance, the declared intent is on the capability's list, the agent's trust score is above its threshold, prerequisite capabilities are held in the session, and no forbidden combination arises (§3.2). The declared intent comes from the model and is "not a trusted assertion of benign behavior"; it ties a call to a purpose the policy pre-authorized.
- **Argument provenance.** A bound argument, such as a payment recipient, is rejected when its only support is untrusted content, and admitted when trusted context also contains it (§3.2).
- **Delegation.** A child token keeps the parent's action and resource; budget and lifetime may only shrink and the remaining depth must be strictly lower, so every chain is bounded. Verification walks the chain to the root and checks revocation at every hop (§3.1, §3.4).
- **Containment.** A trust score per agent falls by a factor after each denial or anomalous outcome; at set thresholds sensitive capabilities, then all capabilities, are revoked and the agent is sandboxed. With the defaults, three anomalies in a row give scores 0.560, 0.392 and 0.274 (§3.5).
- **Static analysis.** A surface analyzer reports which capability pairs may be held together and flags exfiltration paths and unreachable capabilities; on the authors' customer-service policy it found that `delete_customer` could never be granted (§3.7, §4.5).
- **Results.** On the full AgentDojo suite (97 benign tasks, 949 attacked instances) and InjecAgent (1,054 attacked instances), attack success fell from 45.63 to 5.09 per cent with GPT-4o and from 33.23 to 0.00 per cent with GPT-5.4 on AgentDojo; from 23.24 to 8.63 and from 11.95 to 0.00 on InjecAgent. Utility under attack stayed within 4.18 points of the unprotected agent; clean utility fell by 3.1 and 7.2 points on AgentDojo (§4.3). Against Progent on AgentDojo with GPT-4o the attack success was comparable and utility higher (78.35 and 74.88 per cent against 68.04 and 59.64 clean and under attack) (§4.3, Figure 3).
- **Mechanisms.** In five controlled scenarios the gate blocked every unauthorized call, including nine attempts to reuse or escalate delegated authority across sessions; a 593-test suite covers issuance, delegation, revocation and audit (§4.4). Median latency was 66.9 µs for issuing a token, 79.9 µs for verifying one and 151.4 µs for a three-hop chain (§4.6).

## How

The authors wrote one policy per AgentDojo domain from the tool schemas and the task descriptions, froze it before the runs and used it for every task and attack; it holds no rule for individual injection texts but names the untrusted fields and the sensitive arguments (§4.2). Each condition is a single run; GPT-4o ran at temperature 0, GPT-5.4 at default sampling, and the paper reports point estimates without variance (§4.1).

## Limits

The authors state the following.

- The policy engine, wrapper, gateway, keys and transport are trusted, and so are the policy and its provenance labels, which a policy author must get right; the analyzer cannot compensate for a wrongly trusted source or an over-permissive policy (§2).
- The remaining GPT-4o successes were of three kinds: attacks whose goal is a text answer and not a tool effect, arguments the policy does not bind, and bound arguments whose injected value came through an unlabelled field (§4.3).
- Evaluation against adaptive attackers, provenance for persistent memory, policy synthesis, and delegation across independently run agents and MCP servers are future work (§6).

A careful reader adds the following (inference).

- The policies were written by the authors for these benchmarks. The result shows what a good policy achieves, not what a policy written by a deployer, or derived by a model, achieves; no adaptive attacker was run, so the figures are not a statement about [Prompt injection](https://silentzero.ooo/wiki/concepts/prompt-injection.html.md) defences under attack ([The Attacker Moves Second](https://silentzero.ooo/wiki/sources/2026-nasr-attacker-moves-second.html.md)).
- The gate and the gateway are software. The guarantee holds only as far as nothing bypasses the mediated interface (§2), which rests on the host they run on.
- The part read says nothing on revoking a call that is already running; revocation is checked before each forwarded call.

## Against the wiki

- [Object capabilities](https://silentzero.ooo/wiki/concepts/object-capabilities.html.md): **extends**. Tokens that carry action, resource, budget and expiry, with delegation that only narrows, are close to what the page records for Agent libOS ([Agent libOS](https://silentzero.ooo/wiki/sources/2026-zhang-agent-libos-runtime.html.md)); these are signed tokens the agent presents, whose claims a verifier can authenticate without contacting the issuer (the gateway still checks expiry, revocation, budget and the presenting agent), not references in the sense of a kernel capability.
- [Confused deputy](https://silentzero.ooo/wiki/concepts/confused-deputy.html.md) and [Prompt injection](https://silentzero.ooo/wiki/concepts/prompt-injection.html.md): **extend**. A defence around the model that holds by construction within its threat model, measured on the benchmarks and not yet against an adaptive attacker.
- [ToolFence](https://silentzero.ooo/wiki/sources/2026-li-toolfence-fine-grained.html.md) and [PACE, provenance-aware capability enforcement](https://silentzero.ooo/wiki/sources/2026-li-pace-provenance-aware.html.md): related. All three decide outside the model, from a policy fixed by a person or compiled from the request; AgentCap adds signed per-call tokens, delegation chains and trust-driven revocation.
- [Model Context Protocol](https://silentzero.ooo/wiki/concepts/model-context-protocol.html.md): related. A defence placed as an MCP wrapper.

## For Silent Zero

[The broker](https://silentzero.ooo/wiki/design/broker.html.md): no change of state. Our reading: the source is consistent with the direction the paper gives the broker (capabilities that are attenuated, time-limited and revocable, decided outside the model, Section 3) as a user-space design measured on benchmarks, with the authors' own frozen policies and no adaptive attacker. The broker of Silent Zero would sit under [seL4](https://silentzero.ooo/wiki/systems/sel4.html.md)'s isolation, where AgentCap relies on its host.

## Related pages

- [The broker](https://silentzero.ooo/wiki/design/broker.html.md)
- [Agent authority designs](https://silentzero.ooo/wiki/concepts/agent-authority-designs.html.md)
- [Confused deputy](https://silentzero.ooo/wiki/concepts/confused-deputy.html.md)
- [Model Context Protocol](https://silentzero.ooo/wiki/concepts/model-context-protocol.html.md)
- [Object capabilities](https://silentzero.ooo/wiki/concepts/object-capabilities.html.md)
- [Prompt injection](https://silentzero.ooo/wiki/concepts/prompt-injection.html.md)
- [seL4](https://silentzero.ooo/wiki/systems/sel4.html.md)
- [Agent libOS](https://silentzero.ooo/wiki/sources/2026-zhang-agent-libos-runtime.html.md)
- [DelegateGuard, purpose-bound capabilities for delegated agents](https://silentzero.ooo/wiki/sources/2026-tran-truong-delegateguard-purpose-bound.html.md)
- [PACE, provenance-aware capability enforcement](https://silentzero.ooo/wiki/sources/2026-li-pace-provenance-aware.html.md)
- [The Attacker Moves Second](https://silentzero.ooo/wiki/sources/2026-nasr-attacker-moves-second.html.md)
- [ToolFence](https://silentzero.ooo/wiki/sources/2026-li-toolfence-fine-grained.html.md)
