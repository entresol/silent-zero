---
type: system
status: reviewed
sources: [nd-linux-real-time-preemption, 2023-corbet-real-realtime-preemption, 2024-gleixner-git-pull-sched]
short: Linux build option for low-latency scheduling
updated: 2026-12-25
---

# PREEMPT_RT

The configuration of the Linux kernel that makes it real-time in the kernel developers' sense: sleeping locks with priority inheritance and forced-threaded interrupts leave only a few critical paths non-preemptible ([[nd-linux-real-time-preemption]]).

## State, November 2026

Documented in the core API manual of kernel 7.4.0-rc1, with chapters on theory of operation, how real-time kernels differ, porting and configuration; virtualization, networking and firmware appear as sections of the hardware chapter. The theory, differences and hardware chapters were read. The text says the aim is lower latency between a high-priority task becoming runnable and its running, and names no bound in the chapters read ([[nd-linux-real-time-preemption]]).

## History

Real-time preemption first appears in LWN in 2004; its developers rewrote much of the core kernel, and in 2023 the last big obstacle was the kernel's logging, `printk()`, with about 300 patches from 2018 on ([[2023-corbet-real-realtime-preemption]]). The pull request for Linux 6.12, merged on 20 September 2024, says that "after twenty years of development" PREEMPT_RT can be enabled in the mainline kernel, on ARM64, RISC-V and x86; it makes no claim about latency ([[2024-gleixner-git-pull-sched]]). See [[real-time]].

## Licence and code

Part of the Linux kernel; the sources read do not state the licence.

## Related

[[landlock]], [[elisa]], [[wcet-analysis]], [[mixed-criticality]], [[real-time-loops]].

## Open questions

- Whether any worst-case latency has been proven or measured for PREEMPT_RT on a board zOS targets; the chapters read give none.
