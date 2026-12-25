# the AOS layer and control-plane specification

> AOS-0002: a four-layer specification (control, runtime, services, infrastructure) under the AOS boundary; delegation only narrows; no measurement. design, partly read.

Source · Sharma and Shah 2026 · LLM reviewed · updated 2026-12-25 · https://silentzero.ooo/wiki/sources/2026-sharma-agent-operating-system-layer.html

Ankur Sharma and Deep Shah. "The Agent Operating System (AOS): Layer Definitions and Control Plane Specification". [arXiv:2612.32076](https://arxiv.org/abs/2612.32076); the document calls itself AOS-0002 of an "AOS Specification Series" and is dated August 2026. It refines [the AOS reference architecture](https://silentzero.ooo/wiki/sources/2026-sharma-agent-operating-system.html.md) (AOS-0001) by the same authors. Read in part: the front matter, abstract, executive summary, sections 3 to 5, the security section (22), the federation profile (24.4), the open questions and conclusion (27, 28), the first part of the layer definitions and the reference list entries for Linux. The functional chapters on the seven control-plane functions, the data model, interfaces, worked scenarios and appendices were searched for key terms only, and this page makes no claim about them.

## What it shows

- **Four layers by responsibility.** Layer 1 is the Control Plane, Layer 2 the Runtime Plane, Layer 3 the System Services Plane and Layer 4 the Infrastructure Plane. Only Layers 1 and 2 lie inside the AOS boundary; operating systems, containers, databases, model servers and identity providers count as Layer 3, hardware as Layer 4 (abstract, §2, §4).
- **Authorisation apart from execution.** Layer 1 decides what is admissible and issues an authorised execution directive; it must not run the workflow or act as executor of record. Layer 2 must not widen authority or substitute a provider outside the directive (§2, §5.1).
- **Delegation only narrows.** Delegated authority must not exceed its parent in action scope, data scope, budget, geography or validity; revocation must reach dependent directives within the profile's declared bound (§5.1, §22.3). Across organisations the effective authorisation is a monotonic intersection of five constraints, and a conflict with no safe intersection must produce denial or escalation (§24.4).
- **Enforcement sits below the plane.** Layer 1 states obligations in semantic form; Layer 2 must bind each to an available enforcement mechanism or refuse the directive, and a declared but unenforced policy is a configuration defect (§5.4). Linux cgroups, seccomp and security modules are named as Layer 3 mechanisms (§8).
- **Bypass.** The specification says AOS governs only calls that cross its mediation boundary; a `gateway_required` flag is a declaration, not proof, and a profile claiming enforcement must show that direct callers are rejected (§22.7).
- **Fail closed.** High-impact actions must fail closed when authority, policy, trust, approval, descriptor integrity or mandatory audit requirements cannot be established (§22.10).
- **Open items the authors name.** Policy-language mapping, explanation portability and interoperable wire formats; and tests the architecture requires, among them of decision latency, revocation, recovery, audit completeness and cost (§27.3, §27.6). The authors also caution that a confidence score can mislead as an opaque scalar (§27.4).

## How

A normative specification in the style of an RFC, with requirement words used as in BCP 14. It reports no experiment, measurement or proof in the parts read. It describes a reference implementation, aos-core, as evolving; the document says it validates selected concepts but does not define the architecture (document control).

## Limits

The authors say conformance tests can check deterministic boundaries and cannot show that open-ended model reasoning is universally correct (§27.6). A careful reader adds, as our reading of the parts read: the specification asks for evidence that a control was applied (§5.4, §22.7) but not for any assurance that the isolation mechanism itself is sound. It names Linux and Windows only as examples of host services and puts an operating-system kernel out of scope (§3.4); in the parts read it has no hard real-time deadline and no actuator model, and deadlines appear only as constraints on a request.

## Against the wiki

- [the AOS reference architecture](https://silentzero.ooo/wiki/sources/2026-sharma-agent-operating-system.html.md): refines it. The two share the same plane boundary and the same delegation rule; this document adds layers 3 and 4 and the rule on federated authority. No contradiction.
- [Agent operating systems](https://silentzero.ooo/wiki/concepts/agent-operating-systems.html.md): one more design above a host kernel, with no kernel of its own.
- [The broker](https://silentzero.ooo/wiki/design/broker.html.md): the monotone intersection of §24.4 and the bypass rule of §22.7 state, for organisations and gateways, what the broker page says about attenuation and about checks on every tool call. They are requirements, not results.

## For Silent Zero

It bears on the *broker* page as a further statement of the authority layer in policy terms, and it changes the state of no `design/` page. The paper's related-work wording on agent operating systems is not affected. Whether to cite it is for the team.

## Related pages

- [The broker](https://silentzero.ooo/wiki/design/broker.html.md)
- [Agent operating systems](https://silentzero.ooo/wiki/concepts/agent-operating-systems.html.md)
- [the AOS reference architecture](https://silentzero.ooo/wiki/sources/2026-sharma-agent-operating-system.html.md)
