# Confused deputy

> A program misusing one party’s authority for another’s request; capabilities as the remedy. 4 sources; the delegated agent as deputy.

Concept · LLM reviewed · updated 2026-12-28 · 5 sources · https://silentzero.ooo/wiki/concepts/confused-deputy.html

A program that acts with authority from more than one source, and cannot keep them apart, can be tricked into using one party's authority for another party's request. Hardy's compiler held a licence to write in its own directory and wrote a user's debugging output over the billing file there, because the user named it ([The Confused Deputy](https://silentzero.ooo/wiki/sources/1988-hardy-confused-deputy-or.html.md)).

## Why it happens

The request names a resource, and the deputy resolves the name with its own authority. Naming and permission travel separately. Systems that pass references, which both designate and authorise, avoid this case; systems that pass names do not ([The Confused Deputy](https://silentzero.ooo/wiki/sources/1988-hardy-confused-deputy-or.html.md); [Robust Composition](https://silentzero.ooo/wiki/sources/2006-miller-robust-composition-towards.html.md), §3.2, which calls these key-centric and name-centric).

## The remedy

Give the deputy a capability for each resource it may use, and have the requester hand over a capability for the resource it means. The deputy must then designate which authority it uses, and cannot use one it was not given ([The Confused Deputy](https://silentzero.ooo/wiki/sources/1988-hardy-confused-deputy-or.html.md)).

## State, October 2026

The pattern and its remedy have been established since 1988; Miller generalises them into the distinction between name-centric and key-centric designation ([Robust Composition](https://silentzero.ooo/wiki/sources/2006-miller-robust-composition-towards.html.md), §3.2, §3.5).

## Open questions

- How far the analogy to agents holds. The Silent Zero paper argues that indirect prompt injection follows the same pattern (Section 2.4), citing [Indirect prompt injection](https://silentzero.ooo/wiki/sources/2023-greshake-not-what-you.html.md), which frames retrieved prompts as "arbitrary code" and does not use the term, and states that capabilities only limit how far a deceived agent can reach (Section 6). Our reading: the pattern matches, the remedy does not fully carry over. Hardy's deputy was confused by an ambiguous name; an injected agent is subverted in its own decisions and uses capabilities it really holds. See [Prompt injection](https://silentzero.ooo/wiki/concepts/prompt-injection.html.md) and [The broker](https://silentzero.ooo/wiki/design/broker.html.md).
- The authors of [PACE, provenance-aware capability enforcement](https://silentzero.ooo/wiki/sources/2026-li-pace-provenance-aware.html.md) (§1) call attacks through tool metadata a confused deputy and draw authority from the request channel instead of the agent. Our reading: a different remedy from Hardy's.
- A delegated agent can be the deputy: injected text makes it leak data, mint a delegate with more authority or act after revocation. DelegateGuard answers with attenuation, lineage and cascading revocation, and proves a limit: a check blind to content cannot stop leakage through a sink that is authorized and externally visible ([DelegateGuard, purpose-bound capabilities for delegated agents](https://silentzero.ooo/wiki/sources/2026-tran-truong-delegateguard-purpose-bound.html.md), §1, §5.6). Our reading: the remedy covers who holds authority, not what a granted channel carries.

## Sources

- [DelegateGuard, purpose-bound capabilities for delegated agents](https://silentzero.ooo/wiki/sources/2026-tran-truong-delegateguard-purpose-bound.html.md)
- [Indirect prompt injection](https://silentzero.ooo/wiki/sources/2023-greshake-not-what-you.html.md)
- [PACE, provenance-aware capability enforcement](https://silentzero.ooo/wiki/sources/2026-li-pace-provenance-aware.html.md)
- [Robust Composition](https://silentzero.ooo/wiki/sources/2006-miller-robust-composition-towards.html.md)
- [The Confused Deputy](https://silentzero.ooo/wiki/sources/1988-hardy-confused-deputy-or.html.md)

## Related pages

- [The broker](https://silentzero.ooo/wiki/design/broker.html.md)
- [Prompt injection](https://silentzero.ooo/wiki/concepts/prompt-injection.html.md)
- [Landlock](https://silentzero.ooo/wiki/systems/landlock.html.md)
- [OpenShell](https://silentzero.ooo/wiki/systems/openshell.html.md)
- [a systematization of MCP security and safety](https://silentzero.ooo/wiki/sources/2025-gaire-systematization-knowledge-security.html.md)
- [Aegis OS](https://silentzero.ooo/wiki/sources/2026-zhao-aegis-os-transactional.html.md)
- [AGATE, a provenance-based gate for LLM agents](https://silentzero.ooo/wiki/sources/2026-zhang-agate-provenance-based.html.md)
- [AgentCap, capability tokens at the tool boundary](https://silentzero.ooo/wiki/sources/2026-suresh-agentcap-capability-based.html.md)
- [Anderson: Computer Security Technology Planning Study, Vol. II (1972)](https://silentzero.ooo/wiki/sources/1972-anderson-computer-security-technology.html.md)
- [Arm: Device Connect](https://silentzero.ooo/wiki/sources/nd-arm-device-connect.html.md)
- [CARI: cross-boundary adversarial runtime injection in coding-agent workflows](https://silentzero.ooo/wiki/sources/2026-fu-cari-cross-boundary.html.md)
- [Dennis and Van Horn: Programming Semantics for Multiprogrammed Computations (1966)](https://silentzero.ooo/wiki/sources/1966-dennis-programming-semantics-multiprogrammed.html.md)
- [Evolution Under Fire, evolving agent safety harnesses](https://silentzero.ooo/wiki/sources/2026-wang-evolution-under-fire.html.md)
- [Linux kernel documentation: Landlock](https://silentzero.ooo/wiki/sources/nd-linux-landlock-unprivileged-access.html.md)
- [Securing LLM agents needs intent-to-execution integrity](https://silentzero.ooo/wiki/sources/2026-qu-securing-llm-agents.html.md)
- [Taming AI Agents with seL4](https://silentzero.ooo/wiki/sources/2026-alhindi-taming-ai-agents.html.md)
