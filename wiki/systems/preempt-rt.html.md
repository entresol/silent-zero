# PREEMPT_RT

> The Linux real-time configuration: preemptible kernel, threaded interrupts; twenty years from first patches to mainline in Linux 6.12 (2024); no latency bound stated.

System · LLM reviewed · updated 2026-12-25 · 3 sources · https://silentzero.ooo/wiki/systems/preempt-rt.html

The configuration of the Linux kernel that makes it real-time in the kernel developers' sense: sleeping locks with priority inheritance and forced-threaded interrupts leave only a few critical paths non-preemptible ([Linux kernel documentation: real-time preemption](https://silentzero.ooo/wiki/sources/nd-linux-real-time-preemption.html.md)).

## State, November 2026

Documented in the core API manual of kernel 7.4.0-rc1, with chapters on theory of operation, how real-time kernels differ, porting and configuration; virtualization, networking and firmware appear as sections of the hardware chapter. The theory, differences and hardware chapters were read. The text says the aim is lower latency between a high-priority task becoming runnable and its running, and names no bound in the chapters read ([Linux kernel documentation: real-time preemption](https://silentzero.ooo/wiki/sources/nd-linux-real-time-preemption.html.md)).

## History

Real-time preemption first appears in LWN in 2004; its developers rewrote much of the core kernel, and in 2023 the last big obstacle was the kernel's logging, `printk()`, with about 300 patches from 2018 on ([the real realtime preemption end game](https://silentzero.ooo/wiki/sources/2023-corbet-real-realtime-preemption.html.md)). The pull request for Linux 6.12, merged on 20 September 2024, says that "after twenty years of development" PREEMPT_RT can be enabled in the mainline kernel, on ARM64, RISC-V and x86; it makes no claim about latency ([the pull request that enabled PREEMPT_RT in mainline Linux](https://silentzero.ooo/wiki/sources/2024-gleixner-git-pull-sched.html.md)). See [Real time](https://silentzero.ooo/wiki/concepts/real-time.html.md).

## Licence and code

Part of the Linux kernel; the sources read do not state the licence.

## Related

[Landlock](https://silentzero.ooo/wiki/systems/landlock.html.md), [ELISA](https://silentzero.ooo/wiki/systems/elisa.html.md), [WCET analysis](https://silentzero.ooo/wiki/concepts/wcet-analysis.html.md), [Mixed criticality](https://silentzero.ooo/wiki/concepts/mixed-criticality.html.md), [Real-time loops](https://silentzero.ooo/wiki/design/real-time-loops.html.md).

## Open questions

- Whether any worst-case latency has been proven or measured for PREEMPT_RT on a board Silent Zero targets; the chapters read give none.

## Sources

- [Linux kernel documentation: real-time preemption](https://silentzero.ooo/wiki/sources/nd-linux-real-time-preemption.html.md)
- [the pull request that enabled PREEMPT_RT in mainline Linux](https://silentzero.ooo/wiki/sources/2024-gleixner-git-pull-sched.html.md)
- [the real realtime preemption end game](https://silentzero.ooo/wiki/sources/2023-corbet-real-realtime-preemption.html.md)

## Related pages

- [Real-time loops](https://silentzero.ooo/wiki/design/real-time-loops.html.md)
- [Memory-safe code](https://silentzero.ooo/wiki/concepts/memory-safe-code.html.md)
- [Mixed criticality](https://silentzero.ooo/wiki/concepts/mixed-criticality.html.md)
- [Real time](https://silentzero.ooo/wiki/concepts/real-time.html.md)
- [WCET analysis](https://silentzero.ooo/wiki/concepts/wcet-analysis.html.md)
- [ELISA](https://silentzero.ooo/wiki/systems/elisa.html.md)
- [Landlock](https://silentzero.ooo/wiki/systems/landlock.html.md)
- [misconceptions about real-time computing](https://silentzero.ooo/wiki/sources/1988-stankovic-misconceptions-real-time.html.md)
- [NVIDIA joins as a premier member](https://silentzero.ooo/wiki/sources/2026-elisa-enabling-linux-safety.html.md)
- [SYSGO: PikeOS for robotics and humanoids](https://silentzero.ooo/wiki/sources/nd-sysgo-robotics-humanoids.html.md)
