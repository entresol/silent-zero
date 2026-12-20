---
type: design
status: reviewed
sources: [1972-anderson-computer-security-technology, 1982-lamport-byzantine-generals-problem, nd-sel4-microkit-user-manual, 2022-wistoff-systematic-prevention-core, 2026-trustworthy-where-are-we, 2009-klein-sel4-formal-verification, 2018-klein-formally-verified-software, nd-sel4-verified-configurations, 2026-sel4-functional-correctness-proof, 2026-heiser-mcs-safety-os, 2026-trustworthy-guaranteeing-timeliness-mcs, nd-trustworthy-wcet-worst-case, 2026-sillitoe-resurrecting-sel4-wcet, 2026-sel4-release-17, nd-sel4-sel4-roadmap, nd-trustworthy-proof-statistics, 2026-proofcraft-sel4-security-proofs, 2026-heiser-sel4-operating-systems, 2026-heiser-trustworthy-systems-update, 2024-wistoff-fence-t-s, 2026-sison-two-interfaces-sel4, 2025-chen-atmosphere-practical-verified, nd-mars-research-atmosphere, 2026-xu-safel4-rethinking-safe, 2025-leemhuis-zahlen-bitte-linux, nd-apple-xnu-kernel-source, 2026-anthropic-rattle]
short: seL4 with MCS, the base all parts run on
updated: 2026-12-20
---

# The kernel

In zOS the kernel is [[sel4]] with its mixed-criticality extensions. It isolates components, moves messages between them and hands out processor time, and it is the only code at its privilege level (paper, Section 3).

## What it must do

- **Isolate in space.** No component may read or write another's memory or gain authority it was not given.
- **Isolate in time.** An agent that loops or is hijacked must not take the control loop's processor time. See [[mixed-criticality]].
- **Bound its own execution time.** The control loops can keep a deadline only if the kernel beneath them has a bound on its own execution time. See [[wcet-analysis]].

## What exists, and what kind of evidence it is

| Claim | State | Evidence | Source |
| --- | --- | --- | --- |
| Functional correctness of the C code | proven, for the verified configurations | refinement proof in Isabelle/HOL | [[2009-klein-sel4-formal-verification]], [[nd-sel4-verified-configurations]] |
| Functional correctness of the MCS kernel on RISC-V | proven, announced June 2026 (the announcement names neither the level nor 64-bit; RISC-V verified configurations are 64-bit and C-level, per [[nd-sel4-verified-configurations]]) | proof, announced | [[2026-sel4-functional-correctness-proof]] |
| Platforms of the MCS proof on RISC-V | `hifive` (HiFive Unleashed, no longer sold) only; the proof without MCS covers further RISC-V boards, among them the HiFive Premier P550, since release 17.0.0 | release notes | [[2026-sel4-release-17]], [[sifive-hifive]] |
| MCS on 64-bit Arm | under way; the roadmap plans C-level verification for the third quarter of 2027 | plan, none yet | [[2026-sel4-functional-correctness-proof]], [[nd-sel4-sel4-roadmap]] |
| Multikernel configuration for multi-core systems | verification scheduled to complete in the third quarter of 2028 | plan | [[nd-sel4-sel4-roadmap]] |
| Integrity and confidentiality (no timing channels) | proven on AArch32, AArch64, RISC-V (for AArch64 confidentiality see the open questions below); not stated for MCS | proof; on AArch64 a news item of 24 August 2026 also announces the confidentiality proof | [[nd-sel4-verified-configurations]], [[2026-proofcraft-sel4-security-proofs]] |
| Binary correctness | listed for AArch32 only; other architectures not stated | proof | [[nd-sel4-verified-configurations]] |
| Verified kernel under Microkit on the Raspberry Pi 4 | none: the Pi 4B is verified only without MCS, and Microkit always uses MCS | our reading from two sources | [[nd-sel4-verified-configurations]], [[nd-sel4-microkit-user-manual]] |
| A verified microkernel in Rust with Verus instead of seL4's Isabelle proofs | exists: [[atmosphere]], functional correctness and a noninterference proof for one three-container configuration; 6K lines of code, 20.1K of proof, under 2.5 person-years; one big lock, authority by a container tree; the paper describes no time budgets | proof (Verus), SOSP 2025; the paper's proof-to-code ratio is 3.32:1 and its project page says 7.5:1 | [[2025-chen-atmosphere-practical-verified]], [[nd-mars-research-atmosphere]] |
| Kernel boot, [[iommu|IOMMU]]/SMMU | outside every verified configuration | assumed | [[nd-sel4-verified-configurations]] |
| Processor time as capability with enforced budgets | implemented in MCS | covered by the C-level refinement proof in our reading; no theorem on temporal isolation | [[2026-heiser-mcs-safety-os]], [[2026-sel4-functional-correctness-proof]] |
| Containment of a compromised component in the field | demonstrated under a white-box red-team attack, 2017 | test | [[2018-klein-formally-verified-software]] |
| Sound kernel WCET on 32-bit Arm before MCS | existed, archived | static analysis; loop bounds set by hand on ARM11, later proved by translation validation (processor not stated) | [[nd-trustworthy-wcet-worst-case]], [[2026-sillitoe-resurrecting-sel4-wcet]], [[2026-trustworthy-guaranteeing-timeliness-mcs]] |
| WCET of the MCS kernel on 64-bit RISC-V | runs, placeholder values; full-kernel cache analyses (not the whole pipeline) take about an hour (September 2026 slides) | none yet: no bound | [[2026-sillitoe-resurrecting-sel4-wcet]], [[2026-heiser-trustworthy-systems-update]] |
| Sound instruction latencies for CVA6 | expected Q1 2027 | to be proved against the design | [[2026-sillitoe-resurrecting-sel4-wcet]] |
| Verified scope of the proofs | single-core configurations; time mechanisms (MCS) not covered when Heiser's overview was published (April to June 2026) | statement by the article's author | [[2026-heiser-sel4-operating-systems]] |
| Schedulability framework for MCS | planned, September 2027 | none yet | [[2026-heiser-mcs-safety-os]] |
| Time protection against timing channels | implemented in research versions on Arm, x86, RISC-V; proof in progress | measurement on prototypes; no proof | [[2022-wistoff-systematic-prevention-core]], [[2026-trustworthy-where-are-we]]; out-of-order, one core, measurement: [[2024-wistoff-fence-t-s]] |

No current seL4 has a WCET bound on a 64-bit core. Budgets keep an agent from taking more than its share of time, but a deadline also needs the kernel's WCET and a schedulability analysis, and neither exists yet for MCS.

## How the paper uses these sources

- Section 3 cites the seL4 roadmap (seL4 Foundation n.d.-b) for "Its C-level verification is complete for RISC-V"; the primary source is now in the wiki, [[2026-sel4-functional-correctness-proof]], which could be cited directly.
- Section 1 cites Anderson 1972 for the three conditions on a reference monitor and takes the size of the trusted part from the third. Confirmed: [[1972-anderson-computer-security-technology]] states them (see [[reference-monitor]]); its §4.1.1 words the third as testable "exhaustively if necessary". Section 1 cites Lamport et al. 1982 for the word Byzantine; see [[byzantine-faults]].
- Section 4 cites [[2026-heiser-mcs-safety-os]] for "Provable schedulability for MCS remains ongoing research". Confirmed: the slides give September 2027 for the schedulability framework.
- Section 2.3's figure of about 8,700 lines of C meets a third count: a 2026 overview by Heiser gives 8,500 lines of C for 200,000 lines of proof script and 11 person-years ([[2026-heiser-sel4-operating-systems]]). A question on the 8,700 figure is already open as an issue.
- Section 2.3 cites [[2009-klein-sel4-formal-verification]] for the cost of the first proof ("roughly 25 person-years", a repeat "under ten"). The source gives about 22 in total and estimates 8 for a repeat; the project page the paper also cites gives about 25 and a repeat under ten ([[nd-trustworthy-proof-statistics]]). Confirmed against that page, which counts documentation in its total. The same sentence says the proof "covered about 8,700 lines of C"; the page says 7,500 of 8,700 lines were verified.
- Section 3 cites [[nd-sel4-verified-configurations]] for boot and IOMMU lying outside the proof, and the roadmap for AArch64 in the third quarter of 2027. Both are confirmed: [[nd-sel4-sel4-roadmap]] says "C verification completed for RISC-V, to complete for AArch64 Q3/27" for the MCS extensions.
- Section 2.2 cites Leemhuis 2025 for "approached 40 million lines in early 2025, about 25 million of them drivers". Confirmed: [[2025-leemhuis-zahlen-bitte-linux]] gives 39,819,522 lines for Linux 6.13 and about 25 million for drivers, counting comments, documentation and build files; the same article reports that most kernel modules are not loaded on a desktop installation. Section 2.1 cites Apple's README for "Mach survives mainly inside Apple's hybrid XNU kernel": [[nd-apple-xnu-kernel-source]] confirms the hybrid of Mach and FreeBSD components, and does not say "mainly".
- Section 4 cites [[2018-klein-formally-verified-software]] for HACMS. The full text confirms the paper's account.
- Sections 3 and 4 cite [[2026-heiser-mcs-safety-os]] for time as a protected resource. The slides confirm it.
- Section 4 says closing timing side channels needs a hardware instruction that exists only as prototypes, citing [[2022-wistoff-systematic-prevention-core]]. Confirmed for on-core state; [[2026-trustworthy-where-are-we]] shows the proof of time protection for seL4 still in progress.

## Open

- **A rival without a proof.** safeL4, a Rust microkernel with language-level capabilities and no hardware isolation between its safe-Rust domains, reports primitives 1.91 times faster than seL4's on average on one small Arm board; its trusted base includes the Rust toolchain, its `unsafe` code and DMA-capable devices, and it has no IOMMU isolation yet ([[2026-xu-safel4-rethinking-safe]]). Our reading: it answers the cost of hardware isolation, not the question of what is proven. The paper's choice of seL4 rests on the proof, and the paper raises no objection to seL4's isolation cost that safeL4 answers.

- **A language that proves down to the binary.** Anthropic's [[rattle]], a research preview of December 2026, proves user programs on x86-64 Linux down to the executable's bytes; its README calls it "ideal for high assurance kernel development" but says that needs "a freestanding target, model of the hardware, and assembly stubs", none of which it has. Its intermediate code models no device memory or interrupts, it claims nothing about time, and its proof checker, [[antt]], has kernels days old ([[2026-anthropic-rattle]]). Our reading: no rival to seL4's proofs today, and nothing in this table changes; whether zOS should follow it is a question for the team.

- Which 32-bit cores the old analysis covered. Section 4 of the paper says seL4's sound WCET analysis existed "only for the ARM11 processor", following [[nd-trustworthy-wcet-worst-case]]. The sources conflict. The archived page names ARM11; [[2026-sillitoe-resurrecting-sel4-wcet]] (§1) says the *first* analysis, Blackham et al. 2011, was on Armv7; the current project page [[2026-trustworthy-guaranteeing-timeliness-mcs]] and the slides [[2026-heiser-mcs-safety-os]] say Armv6 and Armv7. The ARM1136 is an Armv6 core ([[2009-klein-sel4-formal-verification]], §5.1). All agree the work covered 32-bit Arm before MCS, and the archived page adds that on ARM11 the loop bounds were set by hand. Our reading: "only for ARM11" is narrower than three sources and "sound and complete" is stronger than the archived page for that core; "32-bit Arm, before MCS" is safe. Blackham et al. 2011 and Sewell et al. 2016, not yet covered here, would settle it.
- What Arm's latencies change. Section 4 of the paper says Arm stopped publishing latencies "for its out-of-order cores" and concludes that only an open RISC-V core puts a proof of timing within reach. [[2026-sillitoe-resurrecting-sel4-wcet]] (footnote 1) says Arm stopped for its in-order cores as well and has resumed for them, and plans the analysis on an in-order Armv8 core. Our reading: the paper's conclusion still holds for latencies *proved* against the hardware design, since Arm's would rest on vendor documentation and stay *assumed*; only the wording "for its out-of-order cores" is narrower than the source.
- **Kernel loops without a static bound.** Capability lookups, message cancellation and the MCS scheduling queues walk structures sized at run time, and system design has to bound them ([[2026-sillitoe-resurrecting-sel4-wcet]], §5.1). The project plans WCET per kernel operation, so that a system that never destroys objects after boot gets a lower bound ([[2026-trustworthy-guaranteeing-timeliness-mcs]]). Our reading: a static system fixes object counts and rights at build time, which should help with both. It is open whether that yields the bounds the analysis needs.
- On AArch64 the sources differ on confidentiality. The verified-configurations page and the seL4 news item of 24 August 2026 say it is proven; `CAVEATS.md` of seL4 17.0.0, of 30 October 2026, lists integrity only and says confidentiality and non-interference for AArch64 with hypervisor extensions are "in progress" ([[nd-sel4-verified-configurations]], [[2026-proofcraft-sel4-security-proofs]], [[2026-sel4-release-17]]). The wiki follows the news item and the configurations page. Our reading: the caveats file was probably not updated, which no source confirms; the seL4 Foundation could say which is current.
- The sources say nothing about whether the integrity and confidentiality proofs have been carried to the MCS configuration. Since Microkit always uses MCS, every Microkit-based zOS lacks them for now, and the [[broker]] relies on integrity.
- The MCS proof is a functional-correctness proof. No source states a theorem that budgets keep one component from taking another's processor time; for zOS's claim that an agent cannot starve the control loop, that is *implemented*, not *proven*.
- **The broker's time.** In MCS a passive server runs on its client's budget ([[2026-heiser-mcs-safety-os]]). Whether the zOS broker should be such a server is a design question for the [[static-system]].
- **The gap between kernel and userland.** Userland verification such as Microkit's handler loop assumes certain Hoare-triple requirements about system calls; the triples the manual's English descriptions imply are not proved against the abstract specification, and the group's abstract describes proofs as almost complete for some motivating cases ([[2026-sison-two-interfaces-sel4]], §2). Our reading: a verified zOS component above seL4 inherits this assumption until it is closed.

## Not yet in the wiki

The multicore proof itself. See also [[time-protection]] and, for the layer above, [[static-system]].
