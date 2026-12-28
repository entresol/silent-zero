# Object capabilities

> References that both designate and authorise; permission versus authority; caretaker and membrane; the 1966 C-list model. 8 sources; AgentCap and DelegateGuard as monitor-held capabilities for agents.

Concept · LLM reviewed · updated 2026-12-28 · 10 sources · https://silentzero.ooo/wiki/concepts/object-capabilities.html

A capability is a reference that indivisibly combines designating an object, the permission to use it, and the means to use it. In the object-capability model, a program can obtain a reference only by holding it from the start, by creating the object, by being created with it, or by being handed it by someone who holds it: "only connectivity begets connectivity" ([Robust Composition](https://silentzero.ooo/wiki/sources/2006-miller-robust-composition-towards.html.md), §9.1, §9.2).

## Permission and authority

Permission is what a program may invoke directly. Authority is every effect it can cause, including through others who act on its behalf. Least authority, not least permission, is what limits damage ([Robust Composition](https://silentzero.ooo/wiki/sources/2006-miller-robust-composition-towards.html.md), §8.1).

## Restricting what a capability grants

A capability by itself gives full and lasting access. Restrictions are built from small programs placed in between: a caretaker that forwards calls until it is switched off makes a grant revocable; a membrane that wraps everything passing through keeps the restriction even against a target that tries to hand out direct access ([Robust Composition](https://silentzero.ooo/wiki/sources/2006-miller-robust-composition-towards.html.md), §9.3). Between machines, a revocation that does not arrive fails unsafe, so a grant should lapse by itself when contact is lost (§11.5.3).

## Origin

The list-of-capabilities model is described in Dennis and Van Horn's 1966 article: a computation runs in a sphere of protection given by a C-list, a grant can only pass on authority the granting sphere holds and can narrow a segment's access, and a protected entry point gives a called procedure its own C-list ([Dennis and Van Horn: Programming Semantics for Multiprogrammed Computations (1966)](https://silentzero.ooo/wiki/sources/1966-dennis-programming-semantics-multiprogrammed.html.md)).

## State, October 2026

- In [seL4](https://silentzero.ooo/wiki/systems/sel4.html.md), all kernel objects are reached through capabilities, and the authority-confinement proof shows that no component gains more authority than the access-control policy predicts ([Formally Verified Software in the Real World](https://silentzero.ooo/wiki/sources/2018-klein-formally-verified-software.html.md), §3.1, §3.2). Our reading: in Miller's terms this bounds permission at the kernel level.
- CaMeL attaches tags for provenance and allowed readers to every value an agent handles and checks them before tool calls, calling them capabilities in "the standard security definition" ([Defeating Prompt Injections by Design (CaMeL)](https://silentzero.ooo/wiki/sources/2025-debenedetti-defeating-prompt-injections.html.md), §1, §5.3). Our reading: these are labels for information flow; they designate no resource and convey no authority, so they are related to object capabilities but are not the same thing.
- In hardware, CHERI makes every pointer a capability with bounds and permissions that the processor checks on each memory access and that cannot be forged or widened. CHERIoT adapts it to 32-bit RISC-V embedded cores and adds revocation of capabilities to freed memory ([CHERIoT, complete memory safety for embedded devices](https://silentzero.ooo/wiki/sources/2023-amar-cheriot-complete-memory.html.md), §2.4, §3.3). See [CHERIoT](https://silentzero.ooo/wiki/systems/cheriot.html.md).
- FIDES, like CaMeL, labels data for information flow; the labels convey no authority ([Securing AI agents with information-flow control](https://silentzero.ooo/wiki/sources/2025-costa-securing-ai-agents.html.md); our reading). See [Information-flow control](https://silentzero.ooo/wiki/concepts/information-flow-control.html.md).
- Agent libOS builds typed capabilities in a library: resource, rights, expiry and use counts, with delegation that may narrow a grant but never widen it, and checks at the primitive that touches the resource. Its capabilities live in a Python process on a host and rest on that host ([Agent libOS](https://silentzero.ooo/wiki/sources/2026-zhang-agent-libos-runtime.html.md), §3.1, §9.1).

AgentCap and DelegateGuard, preprints of November and October 2026 (AgentCap revised 3 December), put capability checks outside the model. AgentCap issues signed, short-lived tokens per tool call, bound to action, resource, session and call budget, with delegation chains that may only narrow and revocation by a trust score ([AgentCap, capability tokens at the tool boundary](https://silentzero.ooo/wiki/sources/2026-suresh-agentcap-capability-based.html.md), §3). DelegateGuard grants purpose, labels, operations and sinks, lets a child only narrow them, and revokes a whole subtree at once; its authors prove that such a check, blind to content, cannot stop leakage through a sink that is authorized and externally visible ([DelegateGuard, purpose-bound capabilities for delegated agents](https://silentzero.ooo/wiki/sources/2026-tran-truong-delegateguard-purpose-bound.html.md), §5.6). Our reading: AgentCap's are signed bearer tokens the agent presents, DelegateGuard's are identifiers in a monitor's table; neither is a reference held in the sense of a kernel capability, and in both the guarantee rests on the software that hosts the check.

PACE's "capabilities" are request-compiled records checked by the host (purpose, resource, arguments, budget, expiry, delegation depth) ([PACE, provenance-aware capability enforcement](https://silentzero.ooo/wiki/sources/2026-li-pace-provenance-aware.html.md), §4.1). Our reading: not tokens the agent holds, and closer to per-request policy than to object capabilities.

## Open questions

- How kernel capabilities in seL4 map onto credentials for external services an agent calls. See [The broker](https://silentzero.ooo/wiki/design/broker.html.md).

## Sources

- [Agent libOS](https://silentzero.ooo/wiki/sources/2026-zhang-agent-libos-runtime.html.md)
- [AgentCap, capability tokens at the tool boundary](https://silentzero.ooo/wiki/sources/2026-suresh-agentcap-capability-based.html.md)
- [CHERIoT, complete memory safety for embedded devices](https://silentzero.ooo/wiki/sources/2023-amar-cheriot-complete-memory.html.md)
- [Defeating Prompt Injections by Design (CaMeL)](https://silentzero.ooo/wiki/sources/2025-debenedetti-defeating-prompt-injections.html.md)
- [DelegateGuard, purpose-bound capabilities for delegated agents](https://silentzero.ooo/wiki/sources/2026-tran-truong-delegateguard-purpose-bound.html.md)
- [Dennis and Van Horn: Programming Semantics for Multiprogrammed Computations (1966)](https://silentzero.ooo/wiki/sources/1966-dennis-programming-semantics-multiprogrammed.html.md)
- [Formally Verified Software in the Real World](https://silentzero.ooo/wiki/sources/2018-klein-formally-verified-software.html.md)
- [PACE, provenance-aware capability enforcement](https://silentzero.ooo/wiki/sources/2026-li-pace-provenance-aware.html.md)
- [Robust Composition](https://silentzero.ooo/wiki/sources/2006-miller-robust-composition-towards.html.md)
- [Securing AI agents with information-flow control](https://silentzero.ooo/wiki/sources/2025-costa-securing-ai-agents.html.md)

## Related pages

- [The broker](https://silentzero.ooo/wiki/design/broker.html.md)
- [Information-flow control](https://silentzero.ooo/wiki/concepts/information-flow-control.html.md)
- [CHERIoT](https://silentzero.ooo/wiki/systems/cheriot.html.md)
- [Intent-bound capabilities (IntentCap and its neighbour)](https://silentzero.ooo/wiki/systems/intentcap.html.md)
- [Landlock](https://silentzero.ooo/wiki/systems/landlock.html.md)
- [Model Hardware Standard](https://silentzero.ooo/wiki/systems/model-hardware-standard.html.md)
- [seL4](https://silentzero.ooo/wiki/systems/sel4.html.md)
- [Agent Operating Systems](https://silentzero.ooo/wiki/sources/2026-sharma-agent-operating-systems.html.md)
- [AgenticOS](https://silentzero.ooo/wiki/sources/2026-zhao-agenticos-intent-oriented.html.md)
- [AgentKernel](https://silentzero.ooo/wiki/sources/2026-zou-agentkernel-trust-native.html.md)
- [Android permissions, user attention, comprehension and behavior](https://silentzero.ooo/wiki/sources/2012-felt-android-permissions-user.html.md)
- [Arm: Device Connect](https://silentzero.ooo/wiki/sources/nd-arm-device-connect.html.md)
- [Evolution Under Fire, evolving agent safety harnesses](https://silentzero.ooo/wiki/sources/2026-wang-evolution-under-fire.html.md)
- [Linux kernel documentation: Landlock](https://silentzero.ooo/wiki/sources/nd-linux-landlock-unprivileged-access.html.md)
- [MCP-38](https://silentzero.ooo/wiki/sources/2026-shen-mcp-38-comprehensive.html.md)
- [MOSAIC](https://silentzero.ooo/wiki/sources/2026-wu-mosaic-knowledge-guided.html.md)
- [prompt-injection defences against the agent's own model](https://silentzero.ooo/wiki/sources/2026-chaklosh-agents-model-attacker.html.md)
- [Quine](https://silentzero.ooo/wiki/sources/2026-ke-quine-realizing-llm.html.md)
- [Taming AI Agents with seL4](https://silentzero.ooo/wiki/sources/2026-alhindi-taming-ai-agents.html.md)
- [the AOS reference architecture](https://silentzero.ooo/wiki/sources/2026-sharma-agent-operating-system.html.md)
- [Towards an Agent Operating System](https://silentzero.ooo/wiki/sources/2026-steinder-towards-agent-operating.html.md)
