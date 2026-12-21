---
type: system
status: reviewed
sources: [2009-klein-sel4-formal-verification, 2018-klein-formally-verified-software, nd-sel4-verified-configurations, 2026-sel4-functional-correctness-proof, 2026-heiser-mcs-safety-os, 2026-trustworthy-guaranteeing-timeliness-mcs, nd-trustworthy-wcet-worst-case, 2026-sillitoe-resurrecting-sel4-wcet, 2026-sel4-release-17, 2026-he-neuro-symbolic-proof, 2022-google-announcing-kataos-sparrow, nd-trustworthy-proof-statistics, 2026-proofcraft-sel4-security-proofs, 2026-heiser-sel4-operating-systems, 2026-heiser-trustworthy-systems-update, 2026-sison-two-interfaces-sel4, nd-sel4-proofs-certification, 2026-sel4-sel4-16-0, 2016-heiser-l4-microkernels-lessons, 2026-lu-capbuddy-efficient-physical, nd-apple-xnu-kernel-source, 2024-studer-securing-ros-sel4, nd-sel4-news-proofs-robust, 2026-anthropic-llms-formal-verification, 2026-horowitz-three-specification-bugs, 2026-klein-llm-safe-sel4]
glossary: seL4
updated: 2026-12-20
---

# seL4

A microkernel of the L4 family whose C implementation has a machine-checked proof of [[functional-correctness]], first completed in 2009 for ARMv6 ([[2009-klein-sel4-formal-verification]]). It provides a minimal set of mechanisms: threads, capabilities, virtual address spaces, IPC, notifications and interrupt delivery ([[2018-klein-formally-verified-software]], §3.1). Drivers run in user mode, except the kernel's timer ([[2009-klein-sel4-formal-verification]], §3.3, §3.4). Its proofs are in Isabelle/HOL in the `seL4/l4v` repository ([[nd-sel4-verified-configurations]]).

## Family and history

seL4 belongs to the L4 family of microkernels, which grew out of Liedtke's L3 at GMD, built in the mid-1980s; the name L4 dates from the V2 interface of 1995 (§2.1). The authors of a 2016 retrospective, who worked on seL4, say they wrote it from scratch for verification and that it follows the family's principles of minimality, generality and fast IPC. Its Table II lists 10.2 thousand lines for the ARMv6 kernel, and the text says the kernel stayed about the size of the early versions ([[2016-heiser-l4-microkernels-lessons]], §2.1, §3.1). The same article lists what the line dropped on the way, among them long IPC, IPC timeouts and clans and chiefs, and what it added: notifications (Table IV) and user-level control of kernel memory (§3.4.3). It calls the kernel memory model seL4's main contribution to OS design (§3.4.3). For the origin of the speed claim see [[1993-liedtke-improving-ipc-kernel]].

Apple's XNU, according to its README, combines the Mach kernel with FreeBSD components and the IOKit driver API; the README does not say how much of Mach remains ([[nd-apple-xnu-kernel-source]]).

## Proofs, October 2026

| Property | Where | Source |
| --- | --- | --- |
| Functional correctness at C level | AArch32, AArch64, RISC-V, x86-64, in the verified configurations; fast path covered on Arm only | [[nd-sel4-verified-configurations]] |
| Integrity and confidentiality (storage channels, not timing) | AArch32, AArch64, RISC-V; not stated for MCS | [[nd-sel4-verified-configurations]]; [[2018-klein-formally-verified-software]], §3.2; on AArch64 also the seL4 news item of 24 August 2026, which says the confidentiality proof is finished there and security isolation complete under listed assumptions; `CAVEATS.md` of 17.0.0 says "in progress" for AArch64 with hypervisor extensions, see [[kernel]] ([[2026-proofcraft-sel4-security-proofs]], [[2026-sel4-release-17]]) |
| Binary correctness | listed for AArch32 | [[nd-sel4-verified-configurations]] |
| Functional correctness of the MCS configuration | RISC-V, announced 29 June 2026; port to 64-bit Arm under DARPA's PROVERS programme | [[2026-sel4-functional-correctness-proof]] |
| Platforms with the C-level proof | since release 17.0.0 (30 October 2026), by the release notes' own words, "all 64-bit platforms seL4 support"; they list eight RISC-V platforms and fifteen AArch64 ones. The MCS proof on RISC-V covers `hifive` (HiFive Unleashed) only | [[2026-sel4-release-17]] |
| Kernel boot, [[iommu|IOMMU]] and SMMU, debug interfaces | not covered by any verified configuration | [[nd-sel4-verified-configurations]] |
| Multicore | verification in progress; the verified scope is single-core, with a multikernel configuration under way | [[2026-heiser-mcs-safety-os]]; [[2026-heiser-sel4-operating-systems]] (article dated April to June 2026); slides of September 2026 compare SMP and multikernel by benchmark and state no proof status ([[2026-heiser-trustworthy-systems-update]]) |

An overview by Heiser (published 30 April, current version 26 June 2026) says the MCS time mechanisms were then outside the proofs, with verification expected in 2027; its version date is three days before the announcement of 29 June 2026 above ([[2026-heiser-sel4-operating-systems]]). The documentation page's RISC-V section still called the MCS verification ongoing on 23 October 2026 ([[nd-sel4-verified-configurations]]).

The verification of Microkit's main handler loop by Paturel et al. assumes Hoare triples about seL4 system calls that have not been proved; proving them, including blocking Recv, is ongoing at UNSW ([[2026-sison-two-interfaces-sel4]], §2). See [[microkit]].

In December 2026 a blog post by Horowitz and Dodds of Oath Technologies described three specification issues they had found in the proofs with AI coding agents. The design-level invariant `invs'` had been unsatisfiable since at least 2014, so the refinement theorem from the abstract specification to the C code held vacuously. On x86-64, an interrupt bug in the C code had passed the proof through an assumed machine operation, and page-table invariants ruled out the real boot state. All three were fixed between 23 November and 9 December 2026, the first by deleting an unused invariant ([[2026-horowitz-three-specification-bugs]]). The project answered on 18 December that the validity of the proofs is unaffected and that the team is proving vacuity cannot occur ([[nd-sel4-news-proofs-robust]]). That proof is done for functional correctness on the l4v branch `master`. It was still open on 20 December 2026 for access control and information flow, for the consistency of the machine-operation assumptions and for the C level on the MCS branch ([[2026-klein-llm-safe-sel4]]).

## Releases in 2026

15.0.0 on 31 March (new features; domain schedules added to CAmkES and capDL), 16.0.0 on 22 July (breaking changes for direct users of the API; Microkit 2.3.0 with breaking changes for x86_64) and 17.0.0 on 30 October (fixes in unverified configurations and an audit of unproved code in the verified ones; the announcement thanks Anthropic for reporting issues) ([[2026-sel4-sel4-16-0]]; for the proofs of 17.0.0 see [[2026-sel4-release-17]]). Our reading: three kernel releases in seven months, the last two announced with breaking changes; the news page states no long-term support policy.

## Size and cost

8,700 lines of C and 600 of assembler in 2009 ([[2009-klein-sel4-formal-verification]]); about 10,000 lines of C later ([[2018-klein-formally-verified-software]], §3; [[nd-trustworthy-wcet-worst-case]]); just over 11,000 lines in the 64-bit RISC-V build analysed in 2026 ([[2026-sillitoe-resurrecting-sel4-wcet]], §3). The first proof took about 20 person-years, 11 of them seL4-specific ([[2009-klein-sel4-formal-verification]], §5.2); all seL4-specific proofs to 2018 add up to 18 ([[2018-klein-formally-verified-software]], sidebar). The group's project page gives about 25 person-years for design, documentation, implementation and verification together, a repeat under ten, about 200,000 lines of Isabelle proof script for the 2009 kernel and about 500,000 lines of proof files by 2015. It counts 160 bugs found in the C code, 144 of them during verification, and says the assembler and the boot code, 1,200 lines, are unverified ([[nd-trustworthy-proof-statistics]]). In 2026 a method with a small language model and Isabelle as checker re-proved 77.6 per cent of the still-valid theorems in three evaluation splits of the FVEL benchmark, drawn from seL4's proofs ([[2026-he-neuro-symbolic-proof]]). Heiser's 2026 overview gives 11 person-years, 200,000 lines of proof script and 8,500 lines of C for the first proof, citing Klein et al. 2014; its count of C lines differs from the two above, and it says the proof base is now well over a million lines ([[2026-heiser-sel4-operating-systems]]). Anthropic's Frontier Red Team, in October 2026, used seL4 as its example of the old cost: two person-years to implement and 20 to verify, without naming a source ([[2026-anthropic-llms-formal-verification]]). See [[proof-automation]].

## Time

- **MCS** makes processor time a capability with budget and period. See [[mixed-criticality]].
- **WCET.** A sound analysis existed for 32-bit Arm before MCS and was archived when Arm stopped publishing instruction latencies ([[nd-trustworthy-wcet-worst-case]], [[2026-trustworthy-guaranteeing-timeliness-mcs]]). In the words of Sillitoe et al., seL4 thereby "lost any hard real-time guarantees" (§1). Since 2026 the analysis runs again on 64-bit RISC-V for the MCS configuration, still with placeholder values ([[2026-sillitoe-resurrecting-sel4-wcet]]). See [[wcet-analysis]].

## Certification

The seL4 Foundation argues that the proofs go beyond what Common Criteria EAL 7 and the automotive standard ISO 26262 (ASIL-D) require, and that they fit evidence objectives of DO-178C Level A. Its page names no certificate and no certified product, does not mention IEC 61508, and says that, to its knowledge, Isabelle/HOL has not yet been qualified for a DO-178C certification ([[nd-sel4-proofs-certification]]). See [[safety-certification]].

## In use

Under DARPA's HACMS programme, seL4 carried the mission computer of Boeing's Unmanned Little Bird, which stayed safe under a mid-flight cyberattack in 2017 ([[2018-klein-formally-verified-software]]). A 2026 talk describes a project for Army ground vehicles that is building [[ros|ROS 2]] on seL4 as a separation kernel. Its abstract reports proofs of concept for two configurations; its slides show RTI Connext DDS Micro running natively in a CAmkES component and ROS 2 nodes on seL4 that reach DDS through a proxy in a Linux guest, with the integration of the two under way and the security services planned ([[2026-lide-arsenal-assured-robotics]]). An earlier project, presented in 2024, ran a robotic vehicle's software in VMs on seL4, which a red team did not break, then ported micro-ROS and Micro-XRCE-DDS to seL4 and moved several ROS nodes onto native seL4 threads; both projects name DDS and C++ support as the remaining gaps ([[2024-studer-securing-ros-sel4]]).

## Performance

Round-trip IPC on Intel Skylake: 986 cycles, against 2,717 for Fiasco.OC and 8,157 for Zircon, from Mi et al. 2019 as cited in [[2026-heiser-mcs-safety-os]]. One-way IPC in 2013, by the authors of the 2016 retrospective: 188 cycles on an ARM11, 316 on a Cortex A9 and 301 on a Haswell Core i7 (Table I); they report the ARM11 figure as about 10 per cent better than the fastest kernel they had measured on that hardware (§4.7). The two sets differ in kind (one-way against round trip, other hardware) and are not compared here ([[2016-heiser-l4-microkernels-lessons]]).

Memory allocation above the kernel pays for the capability system too: a November 2026 preprint measures the seL4 library OS's user-level buddy allocator as 33.4 times slower than Linux's (metric not named in the introduction), and a redesign that moves capability bookkeeping off the request path, in its best variant, is 40.1 per cent slower than Linux on single-page allocation on a Raspberry Pi 3B+, the authors' own measurement ([[2026-lu-capbuddy-efficient-physical]], §1, §6.1). Not a kernel measurement and not a bound.

## Not yet in the wiki

CAmkES, the multicore proof. The roadmap is in [[nd-sel4-sel4-roadmap]]. In 2016 the authors of [[2016-heiser-l4-microkernels-lessons]] (§5.2) described a big kernel lock or a multikernel as the multicore options, and a hybrid they were then exploring, a clustered multikernel; for the hybrid they said some formal guarantees would be kept under some assumptions and no longer cover the entire system, and the uniprocessor proof would be retained with small modifications; they made no strong claims. See also [[time-protection]]; systems built on seL4: [[microkit]], [[lionsos]], [[kataos]], [[cohesix]].
