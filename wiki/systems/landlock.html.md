# Landlock

> Linux sandbox a process applies to itself: filesystem, network, capability and namespace rules; part of the hardened-Linux route, and the base of OpenShell’s filesystem layer.

System · LLM reviewed · updated 2026-12-04 · 4 sources · https://silentzero.ooo/wiki/systems/landlock.html

A Linux security module that lets a process, including an unprivileged one, restrict its own filesystem, network, capability and namespace rights, and those of its future children. Rulesets stack with the system-wide access controls ([Linux kernel documentation: Landlock](https://silentzero.ooo/wiki/sources/nd-linux-landlock-unprivileged-access.html.md)). It is the sandboxing route the paper names for a hardened-Linux agent.

## State, November 2026

First in Linux 5.13; the documentation page, dated October 2026 and built for kernel 7.4.0-rc1, describes interface version 12, with network rules for TCP (version 4) and UDP (version 10) and rules for capabilities and namespaces (version 12). It limits rulesets to 16 layers and cannot restrict some special files ([Linux kernel documentation: Landlock](https://silentzero.ooo/wiki/sources/nd-linux-landlock-unprivileged-access.html.md)). NVIDIA's [OpenShell](https://silentzero.ooo/wiki/systems/openshell.html.md) uses it for filesystem confinement in its sandboxes, beside seccomp and network namespaces ([NVIDIA: Overview of OpenShell](https://silentzero.ooo/wiki/sources/nd-nvidia-openshell-overview.html.md), [Kernel-level agent security in OpenShift AI 3.5](https://silentzero.ooo/wiki/sources/2026-red-hat-beyond-container-boundaries.html.md)). A November 2026 preprint runs each candidate agent harness of a defence search in a worker under Landlock and seccomp, with no network or credentials ([Evolution Under Fire, evolving agent safety harnesses](https://silentzero.ooo/wiki/sources/2026-wang-evolution-under-fire.html.md), App. A.1).

## Licence and code

Part of the Linux kernel; the sources read do not state the licence.

## Related

[PREEMPT_RT](https://silentzero.ooo/wiki/systems/preempt-rt.html.md), [OpenShell](https://silentzero.ooo/wiki/systems/openshell.html.md), [Object capabilities](https://silentzero.ooo/wiki/concepts/object-capabilities.html.md), [Confused deputy](https://silentzero.ooo/wiki/concepts/confused-deputy.html.md), [Memory-safe code](https://silentzero.ooo/wiki/concepts/memory-safe-code.html.md).

## Open questions

- Whether any assurance beyond testing exists for the module; the documentation read makes no claim.
- How Landlock rules would express an agent's per-task authority, the job of the [The broker](https://silentzero.ooo/wiki/design/broker.html.md) in Silent Zero.

## Sources

- [Evolution Under Fire, evolving agent safety harnesses](https://silentzero.ooo/wiki/sources/2026-wang-evolution-under-fire.html.md)
- [Kernel-level agent security in OpenShift AI 3.5](https://silentzero.ooo/wiki/sources/2026-red-hat-beyond-container-boundaries.html.md)
- [Linux kernel documentation: Landlock](https://silentzero.ooo/wiki/sources/nd-linux-landlock-unprivileged-access.html.md)
- [NVIDIA: Overview of OpenShell](https://silentzero.ooo/wiki/sources/nd-nvidia-openshell-overview.html.md)

## Related pages

- [The broker](https://silentzero.ooo/wiki/design/broker.html.md)
- [Confused deputy](https://silentzero.ooo/wiki/concepts/confused-deputy.html.md)
- [Memory-safe code](https://silentzero.ooo/wiki/concepts/memory-safe-code.html.md)
- [Object capabilities](https://silentzero.ooo/wiki/concepts/object-capabilities.html.md)
- [Agate](https://silentzero.ooo/wiki/systems/agate.html.md)
- [ELISA](https://silentzero.ooo/wiki/systems/elisa.html.md)
- [Microsoft Execution Containers (MXC)](https://silentzero.ooo/wiki/systems/mxc.html.md)
- [OpenShell](https://silentzero.ooo/wiki/systems/openshell.html.md)
- [PREEMPT_RT](https://silentzero.ooo/wiki/systems/preempt-rt.html.md)
- [Agate, capability microkernels for AI agents](https://silentzero.ooo/wiki/sources/2026-zhao-agate-capability-microkernels.html.md)
- [SYSGO: PikeOS for robotics and humanoids](https://silentzero.ooo/wiki/sources/nd-sysgo-robotics-humanoids.html.md)
