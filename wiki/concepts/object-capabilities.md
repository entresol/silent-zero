---
type: concept
status: reviewed
sources: [1966-dennis-programming-semantics-multiprogrammed, 2006-miller-robust-composition-towards, 2018-klein-formally-verified-software, 2025-debenedetti-defeating-prompt-injections, 2023-amar-cheriot-complete-memory, 2025-costa-securing-ai-agents, 2026-zhang-agent-libos-runtime, 2026-li-pace-provenance-aware]
glossary: Capability
updated: 2026-12-01
---

# Object capabilities

A capability is a reference that indivisibly combines designating an object, the permission to use it, and the means to use it. In the object-capability model, a program can obtain a reference only by holding it from the start, by creating the object, by being created with it, or by being handed it by someone who holds it: "only connectivity begets connectivity" ([[2006-miller-robust-composition-towards]], §9.1, §9.2).

## Permission and authority

Permission is what a program may invoke directly. Authority is every effect it can cause, including through others who act on its behalf. Least authority, not least permission, is what limits damage ([[2006-miller-robust-composition-towards]], §8.1).

## Restricting what a capability grants

A capability by itself gives full and lasting access. Restrictions are built from small programs placed in between: a caretaker that forwards calls until it is switched off makes a grant revocable; a membrane that wraps everything passing through keeps the restriction even against a target that tries to hand out direct access ([[2006-miller-robust-composition-towards]], §9.3). Between machines, a revocation that does not arrive fails unsafe, so a grant should lapse by itself when contact is lost (§11.5.3).

## Origin

The list-of-capabilities model is described in Dennis and Van Horn's 1966 article: a computation runs in a sphere of protection given by a C-list, a grant can only pass on authority the granting sphere holds and can narrow a segment's access, and a protected entry point gives a called procedure its own C-list ([[1966-dennis-programming-semantics-multiprogrammed]]).

## State, October 2026

- In [[sel4]], all kernel objects are reached through capabilities, and the authority-confinement proof shows that no component gains more authority than the access-control policy predicts ([[2018-klein-formally-verified-software]], §3.1, §3.2). Our reading: in Miller's terms this bounds permission at the kernel level.
- CaMeL attaches tags for provenance and allowed readers to every value an agent handles and checks them before tool calls, calling them capabilities in "the standard security definition" ([[2025-debenedetti-defeating-prompt-injections]], §1, §5.3). Our reading: these are labels for information flow; they designate no resource and convey no authority, so they are related to object capabilities but are not the same thing.
- In hardware, CHERI makes every pointer a capability with bounds and permissions that the processor checks on each memory access and that cannot be forged or widened. CHERIoT adapts it to 32-bit RISC-V embedded cores and adds revocation of capabilities to freed memory ([[2023-amar-cheriot-complete-memory]], §2.4, §3.3). See [[cheriot]].
- FIDES, like CaMeL, labels data for information flow; the labels convey no authority ([[2025-costa-securing-ai-agents]]; our reading). See [[information-flow-control]].
- Agent libOS builds typed capabilities in a library: resource, rights, expiry and use counts, with delegation that may narrow a grant but never widen it, and checks at the primitive that touches the resource. Its capabilities live in a Python process on a host and rest on that host ([[2026-zhang-agent-libos-runtime]], §3.1, §9.1).

PACE's "capabilities" are request-compiled records checked by the host (purpose, resource, arguments, budget, expiry, delegation depth) ([[2026-li-pace-provenance-aware]], §4.1). Our reading: not tokens the agent holds, and closer to per-request policy than to object capabilities.

## Open questions

- How kernel capabilities in seL4 map onto credentials for external services an agent calls. See [[broker]].
