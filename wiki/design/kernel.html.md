# The kernel

> SeL4 with MCS as the Silent Zero kernel: proven (C-level correctness; MCS functional correctness on RISC-V), not stated for MCS (integrity, confidentiality), tested (HACMS), assumed (boot, IOMMU); no WCET bound on any 64-bit core yet; the roadmap dates MCS on AArch64 to Q3 2027; which theorems have a non-vacuity proof; Rattle, a language proving to the binary, no rival yet.

Design · LLM reviewed · updated 2026-12-20 · 29 sources · https://silentzero.ooo/wiki/design/kernel.html

In Silent Zero the kernel is [seL4](https://silentzero.ooo/wiki/systems/sel4.html.md) with its mixed-criticality extensions. It isolates components, moves messages between them and hands out processor time, and it is the only code at its privilege level (paper, Section 3).

## What it must do

- **Isolate in space.** No component may read or write another's memory or gain authority it was not given.
- **Isolate in time.** An agent that loops or is hijacked must not take the control loop's processor time. See [Mixed criticality](https://silentzero.ooo/wiki/concepts/mixed-criticality.html.md).
- **Bound its own execution time.** The control loops can keep a deadline only if the kernel beneath them has a bound on its own execution time. See [WCET analysis](https://silentzero.ooo/wiki/concepts/wcet-analysis.html.md).

## What exists, and what kind of evidence it is

| Claim | State | Evidence | Source |
| --- | --- | --- | --- |
| Functional correctness of the C code | proven, for the verified configurations | refinement proof in [Isabelle/HOL](https://silentzero.ooo/wiki/systems/isabelle.html.md) | [seL4, Formal Verification of an OS Kernel](https://silentzero.ooo/wiki/sources/2009-klein-sel4-formal-verification.html.md), [seL4 Foundation: Verified Configurations](https://silentzero.ooo/wiki/sources/nd-sel4-verified-configurations.html.md) |
| Functional correctness of the MCS kernel on RISC-V | proven, announced June 2026 (the announcement names neither the level nor 64-bit; RISC-V verified configurations are 64-bit and C-level, per [seL4 Foundation: Verified Configurations](https://silentzero.ooo/wiki/sources/nd-sel4-verified-configurations.html.md)) | proof, announced | [MCS functional-correctness proof completed on RISC-V](https://silentzero.ooo/wiki/sources/2026-sel4-functional-correctness-proof.html.md) |
| Platforms of the MCS proof on RISC-V | `hifive` (HiFive Unleashed, no longer sold) only; the proof without MCS covers further RISC-V boards, among them the HiFive Premier P550, since release 17.0.0 | release notes | [release 17.0.0](https://silentzero.ooo/wiki/sources/2026-sel4-release-17.html.md), [SiFive and the HiFive boards](https://silentzero.ooo/wiki/systems/sifive-hifive.html.md) |
| MCS on 64-bit Arm | under way; the roadmap plans C-level verification for the third quarter of 2027 | plan, none yet | [MCS functional-correctness proof completed on RISC-V](https://silentzero.ooo/wiki/sources/2026-sel4-functional-correctness-proof.html.md), [seL4 Foundation: Development roadmap](https://silentzero.ooo/wiki/sources/nd-sel4-sel4-roadmap.html.md) |
| Multikernel configuration for multi-core systems | verification scheduled to complete in the third quarter of 2028 | plan | [seL4 Foundation: Development roadmap](https://silentzero.ooo/wiki/sources/nd-sel4-sel4-roadmap.html.md) |
| Integrity and confidentiality (no timing channels) | proven on AArch32, AArch64, RISC-V (for AArch64 confidentiality see the open questions below); not stated for MCS | proof; on AArch64 a news item of 24 August 2026 also announces the confidentiality proof | [seL4 Foundation: Verified Configurations](https://silentzero.ooo/wiki/sources/nd-sel4-verified-configurations.html.md), [security proofs complete on AArch64](https://silentzero.ooo/wiki/sources/2026-proofcraft-sel4-security-proofs.html.md) |
| Binary correctness | listed for AArch32 only; other architectures not stated | proof | [seL4 Foundation: Verified Configurations](https://silentzero.ooo/wiki/sources/nd-sel4-verified-configurations.html.md) |
| Verified kernel under Microkit on the Raspberry Pi 4 | none: the Pi 4B is verified only without MCS, and Microkit always uses MCS | our reading from two sources | [seL4 Foundation: Verified Configurations](https://silentzero.ooo/wiki/sources/nd-sel4-verified-configurations.html.md), [seL4 Microkit: User Manual, v2.3.0](https://silentzero.ooo/wiki/sources/nd-sel4-microkit-user-manual.html.md) |
| A verified microkernel in Rust with Verus instead of seL4's Isabelle proofs | exists: [Atmosphere](https://silentzero.ooo/wiki/systems/atmosphere.html.md), functional correctness and a noninterference proof for one three-container configuration; 6K lines of code, 20.1K of proof, under 2.5 person-years; one big lock, authority by a container tree; the paper describes no time budgets | proof (Verus), SOSP 2025; the paper's proof-to-code ratio is 3.32:1 and its project page says 7.5:1 | [Atmosphere, practical verified kernels with Rust and Verus](https://silentzero.ooo/wiki/sources/2025-chen-atmosphere-practical-verified.html.md), [Mars Research Group: the Atmosphere project page](https://silentzero.ooo/wiki/sources/nd-mars-research-atmosphere.html.md) |
| Kernel boot, [IOMMU](https://silentzero.ooo/wiki/concepts/iommu.html.md)/SMMU | outside every verified configuration | assumed | [seL4 Foundation: Verified Configurations](https://silentzero.ooo/wiki/sources/nd-sel4-verified-configurations.html.md) |
| Processor time as capability with enforced budgets | implemented in MCS | covered by the C-level refinement proof in our reading; no theorem on temporal isolation | [MCS safety, an OS perspective](https://silentzero.ooo/wiki/sources/2026-heiser-mcs-safety-os.html.md), [MCS functional-correctness proof completed on RISC-V](https://silentzero.ooo/wiki/sources/2026-sel4-functional-correctness-proof.html.md) |
| Containment of a compromised component in the field | demonstrated under a white-box red-team attack, 2017 | test | [Formally Verified Software in the Real World](https://silentzero.ooo/wiki/sources/2018-klein-formally-verified-software.html.md) |
| Sound kernel WCET on 32-bit Arm before MCS | existed, archived | static analysis; loop bounds set by hand on ARM11, later proved by translation validation (processor not stated) | [WCET analysis of seL4](https://silentzero.ooo/wiki/sources/nd-trustworthy-wcet-worst-case.html.md), [Resurrecting seL4's WCET Analysis](https://silentzero.ooo/wiki/sources/2026-sillitoe-resurrecting-sel4-wcet.html.md), [Trustworthy Systems: Guaranteeing timeliness of MCS on seL4](https://silentzero.ooo/wiki/sources/2026-trustworthy-guaranteeing-timeliness-mcs.html.md) |
| WCET of the MCS kernel on 64-bit RISC-V | runs, placeholder values; full-kernel cache analyses (not the whole pipeline) take about an hour (September 2026 slides) | none yet: no bound | [Resurrecting seL4's WCET Analysis](https://silentzero.ooo/wiki/sources/2026-sillitoe-resurrecting-sel4-wcet.html.md), [Trustworthy Systems R&D update](https://silentzero.ooo/wiki/sources/2026-heiser-trustworthy-systems-update.html.md) |
| Sound instruction latencies for CVA6 | expected Q1 2027 | to be proved against the design | [Resurrecting seL4's WCET Analysis](https://silentzero.ooo/wiki/sources/2026-sillitoe-resurrecting-sel4-wcet.html.md) |
| Verified scope of the proofs | single-core configurations; time mechanisms (MCS) not covered when Heiser's overview was published (April to June 2026) | statement by the article's author | [seL4 for reliability](https://silentzero.ooo/wiki/sources/2026-heiser-sel4-operating-systems.html.md) |
| Schedulability framework for MCS | planned, September 2027 | none yet | [MCS safety, an OS perspective](https://silentzero.ooo/wiki/sources/2026-heiser-mcs-safety-os.html.md) |
| Time protection against timing channels | implemented in research versions on Arm, x86, RISC-V; proof in progress | measurement on prototypes; no proof | [Systematic Prevention of On-Core Timing Channels](https://silentzero.ooo/wiki/sources/2022-wistoff-systematic-prevention-core.html.md), [Where are we with Time Protection?](https://silentzero.ooo/wiki/sources/2026-trustworthy-where-are-we.html.md); out-of-order, one core, measurement: [fence.t.s for out-of-order cores](https://silentzero.ooo/wiki/sources/2024-wistoff-fence-t-s.html.md) |

No current seL4 has a WCET bound on a 64-bit core. Budgets keep an agent from taking more than its share of time, but a deadline also needs the kernel's WCET and a schedulability analysis, and neither exists yet for MCS.

## How the paper uses these sources

- Section 3 cites the seL4 roadmap (seL4 Foundation n.d.-b) for "Its C-level verification is complete for RISC-V"; the primary source is now in the wiki, [MCS functional-correctness proof completed on RISC-V](https://silentzero.ooo/wiki/sources/2026-sel4-functional-correctness-proof.html.md), which could be cited directly.
- Section 1 cites Anderson 1972 for the three conditions on a reference monitor and takes the size of the trusted part from the third. Confirmed: [Anderson: Computer Security Technology Planning Study, Vol. II (1972)](https://silentzero.ooo/wiki/sources/1972-anderson-computer-security-technology.html.md) states them (see [Reference monitor](https://silentzero.ooo/wiki/concepts/reference-monitor.html.md)); its §4.1.1 words the third as testable "exhaustively if necessary". Section 1 cites Lamport et al. 1982 for the word Byzantine; see [Byzantine faults](https://silentzero.ooo/wiki/concepts/byzantine-faults.html.md).
- Section 4 cites [MCS safety, an OS perspective](https://silentzero.ooo/wiki/sources/2026-heiser-mcs-safety-os.html.md) for "Provable schedulability for MCS remains ongoing research". Confirmed: the slides give September 2027 for the schedulability framework.
- Section 2.3's figure of about 8,700 lines of C meets a third count: a 2026 overview by Heiser gives 8,500 lines of C for 200,000 lines of proof script and 11 person-years ([seL4 for reliability](https://silentzero.ooo/wiki/sources/2026-heiser-sel4-operating-systems.html.md)). A question on the 8,700 figure is already open as an issue.
- Section 2.3 cites [seL4, Formal Verification of an OS Kernel](https://silentzero.ooo/wiki/sources/2009-klein-sel4-formal-verification.html.md) for the cost of the first proof ("roughly 25 person-years", a repeat "under ten"). The source gives about 22 in total and estimates 8 for a repeat; the project page the paper also cites gives about 25 and a repeat under ten ([Trustworthy Systems n.d.: Proof Statistics](https://silentzero.ooo/wiki/sources/nd-trustworthy-proof-statistics.html.md)). Confirmed against that page, which counts documentation in its total. The same sentence says the proof "covered about 8,700 lines of C"; the page says 7,500 of 8,700 lines were verified.
- Section 3 cites [seL4 Foundation: Verified Configurations](https://silentzero.ooo/wiki/sources/nd-sel4-verified-configurations.html.md) for boot and IOMMU lying outside the proof, and the roadmap for AArch64 in the third quarter of 2027. Both are confirmed: [seL4 Foundation: Development roadmap](https://silentzero.ooo/wiki/sources/nd-sel4-sel4-roadmap.html.md) says "C verification completed for RISC-V, to complete for AArch64 Q3/27" for the MCS extensions.
- Section 2.2 cites Leemhuis 2025 for "approached 40 million lines in early 2025, about 25 million of them drivers". Confirmed: [Linux, soon to weigh 40 million lines of code](https://silentzero.ooo/wiki/sources/2025-leemhuis-zahlen-bitte-linux.html.md) gives 39,819,522 lines for Linux 6.13 and about 25 million for drivers, counting comments, documentation and build files; the same article reports that most kernel modules are not loaded on a desktop installation. Section 2.1 cites Apple's README for "Mach survives mainly inside Apple's hybrid XNU kernel": [Apple: the XNU kernel source, README](https://silentzero.ooo/wiki/sources/nd-apple-xnu-kernel-source.html.md) confirms the hybrid of Mach and FreeBSD components, and does not say "mainly".
- Section 4 cites [Formally Verified Software in the Real World](https://silentzero.ooo/wiki/sources/2018-klein-formally-verified-software.html.md) for HACMS. The full text confirms the paper's account.
- Sections 3 and 4 cite [MCS safety, an OS perspective](https://silentzero.ooo/wiki/sources/2026-heiser-mcs-safety-os.html.md) for time as a protected resource. The slides confirm it.
- Section 4 says closing timing side channels needs a hardware instruction that exists only as prototypes, citing [Systematic Prevention of On-Core Timing Channels](https://silentzero.ooo/wiki/sources/2022-wistoff-systematic-prevention-core.html.md). Confirmed for on-core state; [Where are we with Time Protection?](https://silentzero.ooo/wiki/sources/2026-trustworthy-where-are-we.html.md) shows the proof of time protection for seL4 still in progress.

## Open

- **A rival without a proof.** safeL4, a Rust microkernel with language-level capabilities and no hardware isolation between its safe-Rust domains, reports primitives 1.91 times faster than seL4's on average on one small Arm board; its trusted base includes the Rust toolchain, its `unsafe` code and DMA-capable devices, and it has no IOMMU isolation yet ([safeL4, a Rust microkernel without hardware isolation between its domains](https://silentzero.ooo/wiki/sources/2026-xu-safel4-rethinking-safe.html.md)). Our reading: it answers the cost of hardware isolation, not the question of what is proven. The paper's choice of seL4 rests on the proof, and the paper raises no objection to seL4's isolation cost that safeL4 answers.

- **A language that proves down to the binary.** Anthropic's [Rattle](https://silentzero.ooo/wiki/systems/rattle.html.md), a research preview of December 2026, proves user programs on x86-64 Linux down to the executable's bytes; its README calls it "ideal for high assurance kernel development" but says that needs "a freestanding target, model of the hardware, and assembly stubs", none of which it has. Its intermediate code models no device memory or interrupts, it claims nothing about time, and its proof checker, [AnTT](https://silentzero.ooo/wiki/systems/antt.html.md), has kernels days old ([Anthropic 2026e: Rattle (repository, research preview)](https://silentzero.ooo/wiki/sources/2026-anthropic-rattle.html.md)). Our reading: no rival to seL4's proofs today, and nothing in this table changes; whether Silent Zero should follow it is a question for the team.

- Which 32-bit cores the old analysis covered. Section 4 of the paper says seL4's sound WCET analysis existed "only for the ARM11 processor", following [WCET analysis of seL4](https://silentzero.ooo/wiki/sources/nd-trustworthy-wcet-worst-case.html.md). The sources conflict. The archived page names ARM11; [Resurrecting seL4's WCET Analysis](https://silentzero.ooo/wiki/sources/2026-sillitoe-resurrecting-sel4-wcet.html.md) (§1) says the *first* analysis, Blackham et al. 2011, was on Armv7; the current project page [Trustworthy Systems: Guaranteeing timeliness of MCS on seL4](https://silentzero.ooo/wiki/sources/2026-trustworthy-guaranteeing-timeliness-mcs.html.md) and the slides [MCS safety, an OS perspective](https://silentzero.ooo/wiki/sources/2026-heiser-mcs-safety-os.html.md) say Armv6 and Armv7. The ARM1136 is an Armv6 core ([seL4, Formal Verification of an OS Kernel](https://silentzero.ooo/wiki/sources/2009-klein-sel4-formal-verification.html.md), §5.1). All agree the work covered 32-bit Arm before MCS, and the archived page adds that on ARM11 the loop bounds were set by hand. Our reading: "only for ARM11" is narrower than three sources and "sound and complete" is stronger than the archived page for that core; "32-bit Arm, before MCS" is safe. Blackham et al. 2011 and Sewell et al. 2016, not yet covered here, would settle it.
- What Arm's latencies change. Section 4 of the paper says Arm stopped publishing latencies "for its out-of-order cores" and concludes that only an open RISC-V core puts a proof of timing within reach. [Resurrecting seL4's WCET Analysis](https://silentzero.ooo/wiki/sources/2026-sillitoe-resurrecting-sel4-wcet.html.md) (footnote 1) says Arm stopped for its in-order cores as well and has resumed for them, and plans the analysis on an in-order Armv8 core. Our reading: the paper's conclusion still holds for latencies *proved* against the hardware design, since Arm's would rest on vendor documentation and stay *assumed*; only the wording "for its out-of-order cores" is narrower than the source.
- **Kernel loops without a static bound.** Capability lookups, message cancellation and the MCS scheduling queues walk structures sized at run time, and system design has to bound them ([Resurrecting seL4's WCET Analysis](https://silentzero.ooo/wiki/sources/2026-sillitoe-resurrecting-sel4-wcet.html.md), §5.1). The project plans WCET per kernel operation, so that a system that never destroys objects after boot gets a lower bound ([Trustworthy Systems: Guaranteeing timeliness of MCS on seL4](https://silentzero.ooo/wiki/sources/2026-trustworthy-guaranteeing-timeliness-mcs.html.md)). Our reading: a static system fixes object counts and rights at build time, which should help with both. It is open whether that yields the bounds the analysis needs.
- On AArch64 the sources differ on confidentiality. The verified-configurations page and the seL4 news item of 24 August 2026 say it is proven; `CAVEATS.md` of seL4 17.0.0, of 30 October 2026, lists integrity only and says confidentiality and non-interference for AArch64 with hypervisor extensions are "in progress" ([seL4 Foundation: Verified Configurations](https://silentzero.ooo/wiki/sources/nd-sel4-verified-configurations.html.md), [security proofs complete on AArch64](https://silentzero.ooo/wiki/sources/2026-proofcraft-sel4-security-proofs.html.md), [release 17.0.0](https://silentzero.ooo/wiki/sources/2026-sel4-release-17.html.md)). The wiki follows the news item and the configurations page. Our reading: the caveats file was probably not updated, which no source confirms; the seL4 Foundation could say which is current.
- The sources say nothing about whether the integrity and confidentiality proofs have been carried to the MCS configuration. Since Microkit always uses MCS, every Microkit-based Silent Zero lacks them for now, and the [The broker](https://silentzero.ooo/wiki/design/broker.html.md) relies on integrity.
- **Witnesses for the theorems Silent Zero needs.** In December 2026 the end-to-end refinement relation for functional correctness was proved non-empty on l4v's `master`, after a contradiction in the design-level invariant had made the theorem vacuous since at least 2014 ([three specification bugs in seL4](https://silentzero.ooo/wiki/sources/2026-horowitz-three-specification-bugs.html.md)). On 20 December 2026 the MCS branch had the design-level witness but not yet the C-level one. The access-control theorem, which carries integrity, and the information-flow theorems had no such proof yet ([making the seL4 proofs LLM-safe](https://silentzero.ooo/wiki/sources/2026-klein-llm-safe-sel4.html.md)). Our reading: this changes no state in the table, because the proofs stand; it says which parts of the statements Silent Zero relies on are shown to be satisfiable and which are not yet.
- The MCS proof is a functional-correctness proof. No source states a theorem that budgets keep one component from taking another's processor time; for Silent Zero's claim that an agent cannot starve the control loop, that is *implemented*, not *proven*.
- **The broker's time.** In MCS a passive server runs on its client's budget ([MCS safety, an OS perspective](https://silentzero.ooo/wiki/sources/2026-heiser-mcs-safety-os.html.md)). Whether the Silent Zero broker should be such a server is a design question for the [The static system](https://silentzero.ooo/wiki/design/static-system.html.md).
- **The gap between kernel and userland.** Userland verification such as Microkit's handler loop assumes certain Hoare-triple requirements about system calls; the triples the manual's English descriptions imply are not proved against the abstract specification, and the group's abstract describes proofs as almost complete for some motivating cases ([two interfaces for seL4 kernel verification](https://silentzero.ooo/wiki/sources/2026-sison-two-interfaces-sel4.html.md), §2). Our reading: a verified Silent Zero component above seL4 inherits this assumption until it is closed.

## Not yet in the wiki

The multicore proof itself. See also [Time protection](https://silentzero.ooo/wiki/concepts/time-protection.html.md) and, for the layer above, [The static system](https://silentzero.ooo/wiki/design/static-system.html.md).

## Sources

- [Anderson: Computer Security Technology Planning Study, Vol. II (1972)](https://silentzero.ooo/wiki/sources/1972-anderson-computer-security-technology.html.md)
- [Anthropic 2026e: Rattle (repository, research preview)](https://silentzero.ooo/wiki/sources/2026-anthropic-rattle.html.md)
- [Apple: the XNU kernel source, README](https://silentzero.ooo/wiki/sources/nd-apple-xnu-kernel-source.html.md)
- [Atmosphere, practical verified kernels with Rust and Verus](https://silentzero.ooo/wiki/sources/2025-chen-atmosphere-practical-verified.html.md)
- [fence.t.s for out-of-order cores](https://silentzero.ooo/wiki/sources/2024-wistoff-fence-t-s.html.md)
- [Formally Verified Software in the Real World](https://silentzero.ooo/wiki/sources/2018-klein-formally-verified-software.html.md)
- [Lamport, Shostak and Pease: The Byzantine Generals Problem (1982)](https://silentzero.ooo/wiki/sources/1982-lamport-byzantine-generals-problem.html.md)
- [Linux, soon to weigh 40 million lines of code](https://silentzero.ooo/wiki/sources/2025-leemhuis-zahlen-bitte-linux.html.md)
- [making the seL4 proofs LLM-safe](https://silentzero.ooo/wiki/sources/2026-klein-llm-safe-sel4.html.md)
- [Mars Research Group: the Atmosphere project page](https://silentzero.ooo/wiki/sources/nd-mars-research-atmosphere.html.md)
- [MCS functional-correctness proof completed on RISC-V](https://silentzero.ooo/wiki/sources/2026-sel4-functional-correctness-proof.html.md)
- [MCS safety, an OS perspective](https://silentzero.ooo/wiki/sources/2026-heiser-mcs-safety-os.html.md)
- [release 17.0.0](https://silentzero.ooo/wiki/sources/2026-sel4-release-17.html.md)
- [Resurrecting seL4's WCET Analysis](https://silentzero.ooo/wiki/sources/2026-sillitoe-resurrecting-sel4-wcet.html.md)
- [safeL4, a Rust microkernel without hardware isolation between its domains](https://silentzero.ooo/wiki/sources/2026-xu-safel4-rethinking-safe.html.md)
- [security proofs complete on AArch64](https://silentzero.ooo/wiki/sources/2026-proofcraft-sel4-security-proofs.html.md)
- [seL4 for reliability](https://silentzero.ooo/wiki/sources/2026-heiser-sel4-operating-systems.html.md)
- [seL4 Foundation: Development roadmap](https://silentzero.ooo/wiki/sources/nd-sel4-sel4-roadmap.html.md)
- [seL4 Foundation: Verified Configurations](https://silentzero.ooo/wiki/sources/nd-sel4-verified-configurations.html.md)
- [seL4 Microkit: User Manual, v2.3.0](https://silentzero.ooo/wiki/sources/nd-sel4-microkit-user-manual.html.md)
- [seL4, Formal Verification of an OS Kernel](https://silentzero.ooo/wiki/sources/2009-klein-sel4-formal-verification.html.md)
- [Systematic Prevention of On-Core Timing Channels](https://silentzero.ooo/wiki/sources/2022-wistoff-systematic-prevention-core.html.md)
- [three specification bugs in seL4](https://silentzero.ooo/wiki/sources/2026-horowitz-three-specification-bugs.html.md)
- [Trustworthy Systems n.d.: Proof Statistics](https://silentzero.ooo/wiki/sources/nd-trustworthy-proof-statistics.html.md)
- [Trustworthy Systems R&D update](https://silentzero.ooo/wiki/sources/2026-heiser-trustworthy-systems-update.html.md)
- [Trustworthy Systems: Guaranteeing timeliness of MCS on seL4](https://silentzero.ooo/wiki/sources/2026-trustworthy-guaranteeing-timeliness-mcs.html.md)
- [two interfaces for seL4 kernel verification](https://silentzero.ooo/wiki/sources/2026-sison-two-interfaces-sel4.html.md)
- [WCET analysis of seL4](https://silentzero.ooo/wiki/sources/nd-trustworthy-wcet-worst-case.html.md)
- [Where are we with Time Protection?](https://silentzero.ooo/wiki/sources/2026-trustworthy-where-are-we.html.md)

## Related pages

- [Many robots](https://silentzero.ooo/wiki/design/many-robots.html.md)
- [Real-time loops](https://silentzero.ooo/wiki/design/real-time-loops.html.md)
- [The broker](https://silentzero.ooo/wiki/design/broker.html.md)
- [The static system](https://silentzero.ooo/wiki/design/static-system.html.md)
- [Agent operating systems](https://silentzero.ooo/wiki/concepts/agent-operating-systems.html.md)
- [Byzantine faults](https://silentzero.ooo/wiki/concepts/byzantine-faults.html.md)
- [Functional correctness](https://silentzero.ooo/wiki/concepts/functional-correctness.html.md)
- [IOMMU](https://silentzero.ooo/wiki/concepts/iommu.html.md)
- [Mixed criticality](https://silentzero.ooo/wiki/concepts/mixed-criticality.html.md)
- [Proof automation](https://silentzero.ooo/wiki/concepts/proof-automation.html.md)
- [Real time](https://silentzero.ooo/wiki/concepts/real-time.html.md)
- [Reference monitor](https://silentzero.ooo/wiki/concepts/reference-monitor.html.md)
- [Time protection](https://silentzero.ooo/wiki/concepts/time-protection.html.md)
- [WCET analysis](https://silentzero.ooo/wiki/concepts/wcet-analysis.html.md)
- [AnTT](https://silentzero.ooo/wiki/systems/antt.html.md)
- [Atmosphere](https://silentzero.ooo/wiki/systems/atmosphere.html.md)
- [Isabelle](https://silentzero.ooo/wiki/systems/isabelle.html.md)
- [Raspberry Pi](https://silentzero.ooo/wiki/systems/raspberry-pi.html.md)
- [Rattle](https://silentzero.ooo/wiki/systems/rattle.html.md)
- [seL4](https://silentzero.ooo/wiki/systems/sel4.html.md)
- [SiFive and the HiFive boards](https://silentzero.ooo/wiki/systems/sifive-hifive.html.md)
- ["The seL4 proofs are robust"](https://silentzero.ooo/wiki/sources/nd-sel4-news-proofs-robust.html.md)
- [AaOS](https://silentzero.ooo/wiki/sources/2026-huang-agent-runs-ring.html.md)
- [AgentsOS](https://silentzero.ooo/wiki/sources/2026-qu-agentsos-bare-metal-rust.html.md)
- [an empirical study of bugs in formally verified distributed systems](https://silentzero.ooo/wiki/sources/2017-fonseca-empirical-study-correctness.html.md)
- [Anthropic 2026a: Project Glasswing, securing critical software for the AI era](https://silentzero.ooo/wiki/sources/2026-anthropic-project-glasswing-securing.html.md)
- [AutoReal, LLM-driven theorem proving on seL4](https://silentzero.ooo/wiki/sources/2026-unverified-autoreal-sel4-proof.html.md)
- [AutoRocq](https://silentzero.ooo/wiki/sources/2025-tu-agentic-verification-software.html.md)
- [binary verification of seL4 on RISC-V](https://silentzero.ooo/wiki/sources/2021-hensoldt-extended-trustworthiness-binary.html.md)
- [CapBuddy, physical memory management on a capability microkernel](https://silentzero.ooo/wiki/sources/2026-lu-capbuddy-efficient-physical.html.md)
- [CompCert4Lean](https://silentzero.ooo/wiki/sources/2026-wang-compcert4lean-porting-verified.html.md)
- [HENSOLDT Cyber: MiG-V, "Made in Germany RISC-V"](https://silentzero.ooo/wiki/sources/nd-hensoldt-mig-v-made.html.md)
- [Instruction Sets Should Be Free](https://silentzero.ooo/wiki/sources/2014-asanovic-instruction-sets-free.html.md)
- [L4 Microkernels, the Lessons from 20 Years](https://silentzero.ooo/wiki/sources/2016-heiser-l4-microkernels-lessons.html.md)
- [MachCSL, the xv6 kernel proved on RISC-V with AI agents](https://silentzero.ooo/wiki/sources/2026-kaashoek-extending-concurrent-separation.html.md)
- [machine-generated proofs for a verified compiler](https://silentzero.ooo/wiki/sources/2026-paraskevopoulou-machine-generated-machine.html.md)
- [misconceptions about real-time computing](https://silentzero.ooo/wiki/sources/1988-stankovic-misconceptions-real-time.html.md)
- [OSVBench](https://silentzero.ooo/wiki/sources/2025-li-osvbench-benchmarking-llms.html.md)
- [RAIN](https://silentzero.ooo/wiki/sources/2026-zhou-rain-agentic-proof.html.md)
- [seL4 Foundation: the news page, January to October 2026](https://silentzero.ooo/wiki/sources/2026-sel4-sel4-16-0.html.md)
- [seL4 on PC99 (x86-64)](https://silentzero.ooo/wiki/sources/nd-sel4-x64-platform.html.md)
- [SiFive: HiFive Unleashed](https://silentzero.ooo/wiki/sources/nd-sifive-hifive-unleashed.html.md)
- [the Axon compiler](https://silentzero.ooo/wiki/sources/2026-rinard-testing-credible-compilation.html.md)
- [The RISC-V Instruction Set Manual, Volume I](https://silentzero.ooo/wiki/sources/2024-riscv-unprivileged-isa-manual.html.md)
- [Trivet](https://silentzero.ooo/wiki/sources/2026-liao-llvm-translation-validation.html.md)
- [Verus, a practical foundation for systems verification](https://silentzero.ooo/wiki/sources/2024-lattuada-verus-practical-foundation.html.md)
