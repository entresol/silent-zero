# seL4

> The verified microkernel Silent Zero builds on: proofs per architecture and platform, cost, MCS, timing, HACMS; what its foundation says about certification; the 2026 releases; the cost of a user-level allocator; ROS on seL4 in two projects; Anthropic’s cost figure; the vacuous invariant of 2014 to 2026 and its fix.

System · LLM reviewed · updated 2026-12-20 · 26 sources · https://silentzero.ooo/wiki/systems/sel4.html

A microkernel of the L4 family whose C implementation has a machine-checked proof of [Functional correctness](https://silentzero.ooo/wiki/concepts/functional-correctness.html.md), first completed in 2009 for ARMv6 ([seL4, Formal Verification of an OS Kernel](https://silentzero.ooo/wiki/sources/2009-klein-sel4-formal-verification.html.md)). It provides a minimal set of mechanisms: threads, capabilities, virtual address spaces, IPC, notifications and interrupt delivery ([Formally Verified Software in the Real World](https://silentzero.ooo/wiki/sources/2018-klein-formally-verified-software.html.md), §3.1). Drivers run in user mode, except the kernel's timer ([seL4, Formal Verification of an OS Kernel](https://silentzero.ooo/wiki/sources/2009-klein-sel4-formal-verification.html.md), §3.3, §3.4). Its proofs are in Isabelle/HOL in the `seL4/l4v` repository ([seL4 Foundation: Verified Configurations](https://silentzero.ooo/wiki/sources/nd-sel4-verified-configurations.html.md)).

## Family and history

seL4 belongs to the L4 family of microkernels, which grew out of Liedtke's L3 at GMD, built in the mid-1980s; the name L4 dates from the V2 interface of 1995 (§2.1). The authors of a 2016 retrospective, who worked on seL4, say they wrote it from scratch for verification and that it follows the family's principles of minimality, generality and fast IPC. Its Table II lists 10.2 thousand lines for the ARMv6 kernel, and the text says the kernel stayed about the size of the early versions ([L4 Microkernels, the Lessons from 20 Years](https://silentzero.ooo/wiki/sources/2016-heiser-l4-microkernels-lessons.html.md), §2.1, §3.1). The same article lists what the line dropped on the way, among them long IPC, IPC timeouts and clans and chiefs, and what it added: notifications (Table IV) and user-level control of kernel memory (§3.4.3). It calls the kernel memory model seL4's main contribution to OS design (§3.4.3). For the origin of the speed claim see [Improving IPC by Kernel Design](https://silentzero.ooo/wiki/sources/1993-liedtke-improving-ipc-kernel.html.md).

Apple's XNU, according to its README, combines the Mach kernel with FreeBSD components and the IOKit driver API; the README does not say how much of Mach remains ([Apple: the XNU kernel source, README](https://silentzero.ooo/wiki/sources/nd-apple-xnu-kernel-source.html.md)).

## Proofs, October 2026

| Property | Where | Source |
| --- | --- | --- |
| Functional correctness at C level | AArch32, AArch64, RISC-V, x86-64, in the verified configurations; fast path covered on Arm only | [seL4 Foundation: Verified Configurations](https://silentzero.ooo/wiki/sources/nd-sel4-verified-configurations.html.md) |
| Integrity and confidentiality (storage channels, not timing) | AArch32, AArch64, RISC-V; not stated for MCS | [seL4 Foundation: Verified Configurations](https://silentzero.ooo/wiki/sources/nd-sel4-verified-configurations.html.md); [Formally Verified Software in the Real World](https://silentzero.ooo/wiki/sources/2018-klein-formally-verified-software.html.md), §3.2; on AArch64 also the seL4 news item of 24 August 2026, which says the confidentiality proof is finished there and security isolation complete under listed assumptions; `CAVEATS.md` of 17.0.0 says "in progress" for AArch64 with hypervisor extensions, see [The kernel](https://silentzero.ooo/wiki/design/kernel.html.md) ([security proofs complete on AArch64](https://silentzero.ooo/wiki/sources/2026-proofcraft-sel4-security-proofs.html.md), [release 17.0.0](https://silentzero.ooo/wiki/sources/2026-sel4-release-17.html.md)) |
| Binary correctness | listed for AArch32 | [seL4 Foundation: Verified Configurations](https://silentzero.ooo/wiki/sources/nd-sel4-verified-configurations.html.md) |
| Functional correctness of the MCS configuration | RISC-V, announced 29 June 2026; port to 64-bit Arm under DARPA's PROVERS programme | [MCS functional-correctness proof completed on RISC-V](https://silentzero.ooo/wiki/sources/2026-sel4-functional-correctness-proof.html.md) |
| Platforms with the C-level proof | since release 17.0.0 (30 October 2026), by the release notes' own words, "all 64-bit platforms seL4 support"; they list eight RISC-V platforms and fifteen AArch64 ones. The MCS proof on RISC-V covers `hifive` (HiFive Unleashed) only | [release 17.0.0](https://silentzero.ooo/wiki/sources/2026-sel4-release-17.html.md) |
| Kernel boot, [IOMMU](https://silentzero.ooo/wiki/concepts/iommu.html.md) and SMMU, debug interfaces | not covered by any verified configuration | [seL4 Foundation: Verified Configurations](https://silentzero.ooo/wiki/sources/nd-sel4-verified-configurations.html.md) |
| Multicore | verification in progress; the verified scope is single-core, with a multikernel configuration under way | [MCS safety, an OS perspective](https://silentzero.ooo/wiki/sources/2026-heiser-mcs-safety-os.html.md); [seL4 for reliability](https://silentzero.ooo/wiki/sources/2026-heiser-sel4-operating-systems.html.md) (article dated April to June 2026); slides of September 2026 compare SMP and multikernel by benchmark and state no proof status ([Trustworthy Systems R&D update](https://silentzero.ooo/wiki/sources/2026-heiser-trustworthy-systems-update.html.md)) |

An overview by Heiser (published 30 April, current version 26 June 2026) says the MCS time mechanisms were then outside the proofs, with verification expected in 2027; its version date is three days before the announcement of 29 June 2026 above ([seL4 for reliability](https://silentzero.ooo/wiki/sources/2026-heiser-sel4-operating-systems.html.md)). The documentation page's RISC-V section still called the MCS verification ongoing on 23 October 2026 ([seL4 Foundation: Verified Configurations](https://silentzero.ooo/wiki/sources/nd-sel4-verified-configurations.html.md)).

The verification of Microkit's main handler loop by Paturel et al. assumes Hoare triples about seL4 system calls that have not been proved; proving them, including blocking Recv, is ongoing at UNSW ([two interfaces for seL4 kernel verification](https://silentzero.ooo/wiki/sources/2026-sison-two-interfaces-sel4.html.md), §2). See [Microkit](https://silentzero.ooo/wiki/systems/microkit.html.md).

In December 2026 a blog post by Horowitz and Dodds of Oath Technologies described three specification issues they had found in the proofs with AI coding agents. The design-level invariant `invs'` had been unsatisfiable since at least 2014, so the refinement theorem from the abstract specification to the C code held vacuously. On x86-64, an interrupt bug in the C code had passed the proof through an assumed machine operation, and page-table invariants ruled out the real boot state. All three were fixed between 23 November and 9 December 2026, the first by deleting an unused invariant ([three specification bugs in seL4](https://silentzero.ooo/wiki/sources/2026-horowitz-three-specification-bugs.html.md)). The project answered on 18 December that the validity of the proofs is unaffected and that the team is proving vacuity cannot occur (["The seL4 proofs are robust"](https://silentzero.ooo/wiki/sources/nd-sel4-news-proofs-robust.html.md)). That proof is done for functional correctness on the l4v branch `master`. It was still open on 20 December 2026 for access control and information flow, for the consistency of the machine-operation assumptions and for the C level on the MCS branch ([making the seL4 proofs LLM-safe](https://silentzero.ooo/wiki/sources/2026-klein-llm-safe-sel4.html.md)).

## Releases in 2026

15.0.0 on 31 March (new features; domain schedules added to CAmkES and capDL), 16.0.0 on 22 July (breaking changes for direct users of the API; Microkit 2.3.0 with breaking changes for x86_64) and 17.0.0 on 30 October (fixes in unverified configurations and an audit of unproved code in the verified ones; the announcement thanks Anthropic for reporting issues) ([seL4 Foundation: the news page, January to October 2026](https://silentzero.ooo/wiki/sources/2026-sel4-sel4-16-0.html.md); for the proofs of 17.0.0 see [release 17.0.0](https://silentzero.ooo/wiki/sources/2026-sel4-release-17.html.md)). Our reading: three kernel releases in seven months, the last two announced with breaking changes; the news page states no long-term support policy.

## Size and cost

8,700 lines of C and 600 of assembler in 2009 ([seL4, Formal Verification of an OS Kernel](https://silentzero.ooo/wiki/sources/2009-klein-sel4-formal-verification.html.md)); about 10,000 lines of C later ([Formally Verified Software in the Real World](https://silentzero.ooo/wiki/sources/2018-klein-formally-verified-software.html.md), §3; [WCET analysis of seL4](https://silentzero.ooo/wiki/sources/nd-trustworthy-wcet-worst-case.html.md)); just over 11,000 lines in the 64-bit RISC-V build analysed in 2026 ([Resurrecting seL4's WCET Analysis](https://silentzero.ooo/wiki/sources/2026-sillitoe-resurrecting-sel4-wcet.html.md), §3). The first proof took about 20 person-years, 11 of them seL4-specific ([seL4, Formal Verification of an OS Kernel](https://silentzero.ooo/wiki/sources/2009-klein-sel4-formal-verification.html.md), §5.2); all seL4-specific proofs to 2018 add up to 18 ([Formally Verified Software in the Real World](https://silentzero.ooo/wiki/sources/2018-klein-formally-verified-software.html.md), sidebar). The group's project page gives about 25 person-years for design, documentation, implementation and verification together, a repeat under ten, about 200,000 lines of Isabelle proof script for the 2009 kernel and about 500,000 lines of proof files by 2015. It counts 160 bugs found in the C code, 144 of them during verification, and says the assembler and the boot code, 1,200 lines, are unverified ([Trustworthy Systems n.d.: Proof Statistics](https://silentzero.ooo/wiki/sources/nd-trustworthy-proof-statistics.html.md)). In 2026 a method with a small language model and Isabelle as checker re-proved 77.6 per cent of the still-valid theorems in three evaluation splits of the FVEL benchmark, drawn from seL4's proofs ([Neuro-symbolic proof generation for seL4](https://silentzero.ooo/wiki/sources/2026-he-neuro-symbolic-proof.html.md)). Heiser's 2026 overview gives 11 person-years, 200,000 lines of proof script and 8,500 lines of C for the first proof, citing Klein et al. 2014; its count of C lines differs from the two above, and it says the proof base is now well over a million lines ([seL4 for reliability](https://silentzero.ooo/wiki/sources/2026-heiser-sel4-operating-systems.html.md)). Anthropic's Frontier Red Team, in October 2026, used seL4 as its example of the old cost: two person-years to implement and 20 to verify, without naming a source ([LLMs are making formal software verification feasible at a much larger scale](https://silentzero.ooo/wiki/sources/2026-anthropic-llms-formal-verification.html.md)). See [Proof automation](https://silentzero.ooo/wiki/concepts/proof-automation.html.md).

## Time

- **MCS** makes processor time a capability with budget and period. See [Mixed criticality](https://silentzero.ooo/wiki/concepts/mixed-criticality.html.md).
- **WCET.** A sound analysis existed for 32-bit Arm before MCS and was archived when Arm stopped publishing instruction latencies ([WCET analysis of seL4](https://silentzero.ooo/wiki/sources/nd-trustworthy-wcet-worst-case.html.md), [Trustworthy Systems: Guaranteeing timeliness of MCS on seL4](https://silentzero.ooo/wiki/sources/2026-trustworthy-guaranteeing-timeliness-mcs.html.md)). In the words of Sillitoe et al., seL4 thereby "lost any hard real-time guarantees" (§1). Since 2026 the analysis runs again on 64-bit RISC-V for the MCS configuration, still with placeholder values ([Resurrecting seL4's WCET Analysis](https://silentzero.ooo/wiki/sources/2026-sillitoe-resurrecting-sel4-wcet.html.md)). See [WCET analysis](https://silentzero.ooo/wiki/concepts/wcet-analysis.html.md).

## Certification

The seL4 Foundation argues that the proofs go beyond what Common Criteria EAL 7 and the automotive standard ISO 26262 (ASIL-D) require, and that they fit evidence objectives of DO-178C Level A. Its page names no certificate and no certified product, does not mention IEC 61508, and says that, to its knowledge, Isabelle/HOL has not yet been qualified for a DO-178C certification ([seL4 Foundation: seL4 proofs and certification](https://silentzero.ooo/wiki/sources/nd-sel4-proofs-certification.html.md)). See [Safety certification](https://silentzero.ooo/wiki/concepts/safety-certification.html.md).

## In use

Under DARPA's HACMS programme, seL4 carried the mission computer of Boeing's Unmanned Little Bird, which stayed safe under a mid-flight cyberattack in 2017 ([Formally Verified Software in the Real World](https://silentzero.ooo/wiki/sources/2018-klein-formally-verified-software.html.md)). A 2026 talk describes a project for Army ground vehicles that is building [ROS 2](https://silentzero.ooo/wiki/systems/ros.html.md) on seL4 as a separation kernel. Its abstract reports proofs of concept for two configurations; its slides show RTI Connext DDS Micro running natively in a CAmkES component and ROS 2 nodes on seL4 that reach DDS through a proxy in a Linux guest, with the integration of the two under way and the security services planned ([ARSENAL](https://silentzero.ooo/wiki/sources/2026-lide-arsenal-assured-robotics.html.md)). An earlier project, presented in 2024, ran a robotic vehicle's software in VMs on seL4, which a red team did not break, then ported micro-ROS and Micro-XRCE-DDS to seL4 and moved several ROS nodes onto native seL4 threads; both projects name DDS and C++ support as the remaining gaps ([securing ROS systems with seL4](https://silentzero.ooo/wiki/sources/2024-studer-securing-ros-sel4.html.md)).

## Performance

Round-trip IPC on Intel Skylake: 986 cycles, against 2,717 for Fiasco.OC and 8,157 for Zircon, from Mi et al. 2019 as cited in [MCS safety, an OS perspective](https://silentzero.ooo/wiki/sources/2026-heiser-mcs-safety-os.html.md). One-way IPC in 2013, by the authors of the 2016 retrospective: 188 cycles on an ARM11, 316 on a Cortex A9 and 301 on a Haswell Core i7 (Table I); they report the ARM11 figure as about 10 per cent better than the fastest kernel they had measured on that hardware (§4.7). The two sets differ in kind (one-way against round trip, other hardware) and are not compared here ([L4 Microkernels, the Lessons from 20 Years](https://silentzero.ooo/wiki/sources/2016-heiser-l4-microkernels-lessons.html.md)).

Memory allocation above the kernel pays for the capability system too: a November 2026 preprint measures the seL4 library OS's user-level buddy allocator as 33.4 times slower than Linux's (metric not named in the introduction), and a redesign that moves capability bookkeeping off the request path, in its best variant, is 40.1 per cent slower than Linux on single-page allocation on a Raspberry Pi 3B+, the authors' own measurement ([CapBuddy, physical memory management on a capability microkernel](https://silentzero.ooo/wiki/sources/2026-lu-capbuddy-efficient-physical.html.md), §1, §6.1). Not a kernel measurement and not a bound.

## Not yet in the wiki

CAmkES, the multicore proof. The roadmap is in [seL4 Foundation: Development roadmap](https://silentzero.ooo/wiki/sources/nd-sel4-sel4-roadmap.html.md). In 2016 the authors of [L4 Microkernels, the Lessons from 20 Years](https://silentzero.ooo/wiki/sources/2016-heiser-l4-microkernels-lessons.html.md) (§5.2) described a big kernel lock or a multikernel as the multicore options, and a hybrid they were then exploring, a clustered multikernel; for the hybrid they said some formal guarantees would be kept under some assumptions and no longer cover the entire system, and the uniprocessor proof would be retained with small modifications; they made no strong claims. See also [Time protection](https://silentzero.ooo/wiki/concepts/time-protection.html.md); systems built on seL4: [Microkit](https://silentzero.ooo/wiki/systems/microkit.html.md), [LionsOS](https://silentzero.ooo/wiki/systems/lionsos.html.md), [KataOS](https://silentzero.ooo/wiki/systems/kataos.html.md), [Cohesix](https://silentzero.ooo/wiki/systems/cohesix.html.md).

## Sources

- ["The seL4 proofs are robust"](https://silentzero.ooo/wiki/sources/nd-sel4-news-proofs-robust.html.md)
- [Announcing KataOS and Sparrow](https://silentzero.ooo/wiki/sources/2022-google-announcing-kataos-sparrow.html.md)
- [Apple: the XNU kernel source, README](https://silentzero.ooo/wiki/sources/nd-apple-xnu-kernel-source.html.md)
- [CapBuddy, physical memory management on a capability microkernel](https://silentzero.ooo/wiki/sources/2026-lu-capbuddy-efficient-physical.html.md)
- [Formally Verified Software in the Real World](https://silentzero.ooo/wiki/sources/2018-klein-formally-verified-software.html.md)
- [L4 Microkernels, the Lessons from 20 Years](https://silentzero.ooo/wiki/sources/2016-heiser-l4-microkernels-lessons.html.md)
- [LLMs are making formal software verification feasible at a much larger scale](https://silentzero.ooo/wiki/sources/2026-anthropic-llms-formal-verification.html.md)
- [making the seL4 proofs LLM-safe](https://silentzero.ooo/wiki/sources/2026-klein-llm-safe-sel4.html.md)
- [MCS functional-correctness proof completed on RISC-V](https://silentzero.ooo/wiki/sources/2026-sel4-functional-correctness-proof.html.md)
- [MCS safety, an OS perspective](https://silentzero.ooo/wiki/sources/2026-heiser-mcs-safety-os.html.md)
- [Neuro-symbolic proof generation for seL4](https://silentzero.ooo/wiki/sources/2026-he-neuro-symbolic-proof.html.md)
- [release 17.0.0](https://silentzero.ooo/wiki/sources/2026-sel4-release-17.html.md)
- [Resurrecting seL4's WCET Analysis](https://silentzero.ooo/wiki/sources/2026-sillitoe-resurrecting-sel4-wcet.html.md)
- [securing ROS systems with seL4](https://silentzero.ooo/wiki/sources/2024-studer-securing-ros-sel4.html.md)
- [security proofs complete on AArch64](https://silentzero.ooo/wiki/sources/2026-proofcraft-sel4-security-proofs.html.md)
- [seL4 for reliability](https://silentzero.ooo/wiki/sources/2026-heiser-sel4-operating-systems.html.md)
- [seL4 Foundation: seL4 proofs and certification](https://silentzero.ooo/wiki/sources/nd-sel4-proofs-certification.html.md)
- [seL4 Foundation: the news page, January to October 2026](https://silentzero.ooo/wiki/sources/2026-sel4-sel4-16-0.html.md)
- [seL4 Foundation: Verified Configurations](https://silentzero.ooo/wiki/sources/nd-sel4-verified-configurations.html.md)
- [seL4, Formal Verification of an OS Kernel](https://silentzero.ooo/wiki/sources/2009-klein-sel4-formal-verification.html.md)
- [three specification bugs in seL4](https://silentzero.ooo/wiki/sources/2026-horowitz-three-specification-bugs.html.md)
- [Trustworthy Systems n.d.: Proof Statistics](https://silentzero.ooo/wiki/sources/nd-trustworthy-proof-statistics.html.md)
- [Trustworthy Systems R&D update](https://silentzero.ooo/wiki/sources/2026-heiser-trustworthy-systems-update.html.md)
- [Trustworthy Systems: Guaranteeing timeliness of MCS on seL4](https://silentzero.ooo/wiki/sources/2026-trustworthy-guaranteeing-timeliness-mcs.html.md)
- [two interfaces for seL4 kernel verification](https://silentzero.ooo/wiki/sources/2026-sison-two-interfaces-sel4.html.md)
- [WCET analysis of seL4](https://silentzero.ooo/wiki/sources/nd-trustworthy-wcet-worst-case.html.md)

## Related pages

- [Many robots](https://silentzero.ooo/wiki/design/many-robots.html.md)
- [The kernel](https://silentzero.ooo/wiki/design/kernel.html.md)
- [Functional correctness](https://silentzero.ooo/wiki/concepts/functional-correctness.html.md)
- [IOMMU](https://silentzero.ooo/wiki/concepts/iommu.html.md)
- [Mixed criticality](https://silentzero.ooo/wiki/concepts/mixed-criticality.html.md)
- [Object capabilities](https://silentzero.ooo/wiki/concepts/object-capabilities.html.md)
- [Proof automation](https://silentzero.ooo/wiki/concepts/proof-automation.html.md)
- [Reference monitor](https://silentzero.ooo/wiki/concepts/reference-monitor.html.md)
- [Safety certification](https://silentzero.ooo/wiki/concepts/safety-certification.html.md)
- [Time protection](https://silentzero.ooo/wiki/concepts/time-protection.html.md)
- [WCET analysis](https://silentzero.ooo/wiki/concepts/wcet-analysis.html.md)
- [Agate](https://silentzero.ooo/wiki/systems/agate.html.md)
- [agentOS](https://silentzero.ooo/wiki/systems/agentos.html.md)
- [AnTT](https://silentzero.ooo/wiki/systems/antt.html.md)
- [Atmosphere](https://silentzero.ooo/wiki/systems/atmosphere.html.md)
- [Cohesix](https://silentzero.ooo/wiki/systems/cohesix.html.md)
- [DDS](https://silentzero.ooo/wiki/systems/dds.html.md)
- [Isabelle](https://silentzero.ooo/wiki/systems/isabelle.html.md)
- [KataOS](https://silentzero.ooo/wiki/systems/kataos.html.md)
- [LionsOS](https://silentzero.ooo/wiki/systems/lionsos.html.md)
- [Microkit](https://silentzero.ooo/wiki/systems/microkit.html.md)
- [NVIDIA Halos for Robotics](https://silentzero.ooo/wiki/systems/nvidia-halos.html.md)
- [PikeOS](https://silentzero.ooo/wiki/systems/pikeos.html.md)
- [Rocq](https://silentzero.ooo/wiki/systems/rocq.html.md)
- [ROS and ROS 2](https://silentzero.ooo/wiki/systems/ros.html.md)
- [SpecOS](https://silentzero.ooo/wiki/systems/specos.html.md)
- [access control as verified parse constraints](https://silentzero.ooo/wiki/sources/2026-iammongkol-access-control-verified.html.md)
- [AgentCap, capability tokens at the tool boundary](https://silentzero.ooo/wiki/sources/2026-suresh-agentcap-capability-based.html.md)
- [AgentKernel](https://silentzero.ooo/wiki/sources/2026-zou-agentkernel-trust-native.html.md)
- [agentOS, an operating system for agents on seL4](https://silentzero.ooo/wiki/sources/2026-hubbard-agentos-operating-system.html.md)
- [an empirical study of bugs in formally verified distributed systems](https://silentzero.ooo/wiki/sources/2017-fonseca-empirical-study-correctness.html.md)
- [Anderson: Computer Security Technology Planning Study, Vol. II (1972)](https://silentzero.ooo/wiki/sources/1972-anderson-computer-security-technology.html.md)
- [Anthropic 2026a: Project Glasswing, securing critical software for the AI era](https://silentzero.ooo/wiki/sources/2026-anthropic-project-glasswing-securing.html.md)
- [ARSENAL](https://silentzero.ooo/wiki/sources/2026-lide-arsenal-assured-robotics.html.md)
- [AutoRocq](https://silentzero.ooo/wiki/sources/2025-tu-agentic-verification-software.html.md)
- [binary verification of seL4 on RISC-V](https://silentzero.ooo/wiki/sources/2021-hensoldt-extended-trustworthiness-binary.html.md)
- [CoreFi](https://silentzero.ooo/wiki/sources/2026-liu-corefi-core-calculus.html.md)
- [Fast, Secure, Adaptable: LionsOS Design, Implementation and Performance](https://silentzero.ooo/wiki/sources/2025-heiser-fast-secure-adaptable.html.md)
- [HENSOLDT Cyber: MiG-V, "Made in Germany RISC-V"](https://silentzero.ooo/wiki/sources/nd-hensoldt-mig-v-made.html.md)
- [Improving IPC by Kernel Design](https://silentzero.ooo/wiki/sources/1993-liedtke-improving-ipc-kernel.html.md)
- [Inside Halos for Robotics](https://silentzero.ooo/wiki/sources/2026-nvidia-inside-halos-robotics.html.md)
- [Isabelle (undated): What is Isabelle?](https://silentzero.ooo/wiki/sources/nd-isabelle-what-is-isabelle.html.md)
- [Linux, soon to weigh 40 million lines of code](https://silentzero.ooo/wiki/sources/2025-leemhuis-zahlen-bitte-linux.html.md)
- [MachCSL, the xv6 kernel proved on RISC-V with AI agents](https://silentzero.ooo/wiki/sources/2026-kaashoek-extending-concurrent-separation.html.md)
- [OSVBench](https://silentzero.ooo/wiki/sources/2025-li-osvbench-benchmarking-llms.html.md)
- [Robust Composition](https://silentzero.ooo/wiki/sources/2006-miller-robust-composition-towards.html.md)
- [safeL4, a Rust microkernel without hardware isolation between its domains](https://silentzero.ooo/wiki/sources/2026-xu-safel4-rethinking-safe.html.md)
- [seL4 Foundation: Development roadmap](https://silentzero.ooo/wiki/sources/nd-sel4-sel4-roadmap.html.md)
- [seL4 Microkit: User Manual, v2.3.0](https://silentzero.ooo/wiki/sources/nd-sel4-microkit-user-manual.html.md)
- [Systematic Prevention of On-Core Timing Channels](https://silentzero.ooo/wiki/sources/2022-wistoff-systematic-prevention-core.html.md)
- [Taming AI Agents with seL4](https://silentzero.ooo/wiki/sources/2026-alhindi-taming-ai-agents.html.md)
- [Trustworthy Systems: LionsOS](https://silentzero.ooo/wiki/sources/2026-trustworthy-lionsos.html.md)
- [Verifying Device Drivers with Pancake](https://silentzero.ooo/wiki/sources/2025-zhao-verifying-device-drivers.html.md)
