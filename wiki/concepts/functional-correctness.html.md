# Functional correctness

> What seL4’s refinement proof gives, what it assumes, where it holds; proofs to the binary on a tested machine model; a proved parser whose grammar says other than meant; why a theorem needs a witness.

Concept · LLM reviewed · updated 2026-12-20 · 11 sources · https://silentzero.ooo/wiki/concepts/functional-correctness.html

A program is functionally correct when every behaviour of its implementation is allowed by its specification. For [seL4](https://silentzero.ooo/wiki/systems/sel4.html.md) it is proved as refinement: the C code refines an abstract specification, so every property proved as a Hoare triple about the specification also holds for the code ([seL4, Formal Verification of an OS Kernel](https://silentzero.ooo/wiki/sources/2009-klein-sel4-formal-verification.html.md), §2.3).

## What it gives and what it does not

- It rules out whole classes of bugs at once. For seL4 the proof implies that the kernel never crashes, never dereferences a null or misaligned pointer and that every system call terminates, under the proof's assumptions ([seL4, Formal Verification of an OS Kernel](https://silentzero.ooo/wiki/sources/2009-klein-sel4-formal-verification.html.md), §4.5).
- It says nothing about whether the specification is what a user wants. The authors grant this point to "a cynic" and answer that the specification is simpler and more abstract than the code ([seL4, Formal Verification of an OS Kernel](https://silentzero.ooo/wiki/sources/2009-klein-sel4-formal-verification.html.md), §4.5).
- It holds only under its assumptions: compiler, assembly, hardware, and for seL4 the boot code and cache and TLB maintenance ([seL4, Formal Verification of an OS Kernel](https://silentzero.ooo/wiki/sources/2009-klein-sel4-formal-verification.html.md), §4.4, §4.5). Binary verification later removed the compiler from this list for ARMv7 ([Formally Verified Software in the Real World](https://silentzero.ooo/wiki/sources/2018-klein-formally-verified-software.html.md), §3.2).
- It is the base for security proofs. Properties proved as Hoare triples about the abstract specification carry over to the code through refinement, though "not all security properties can be" stated that way ([seL4, Formal Verification of an OS Kernel](https://silentzero.ooo/wiki/sources/2009-klein-sel4-formal-verification.html.md), §2.3). Integrity and intransitive non-interference have been proved for seL4 ([Formally Verified Software in the Real World](https://silentzero.ooo/wiki/sources/2018-klein-formally-verified-software.html.md), §3.2); how confidentiality reaches the code is not explained in the wiki's sources.
- It has not been proved that seL4's abstract specification meets the Hoare triples that the English descriptions of system calls in the reference manual imply. The group works on it; Recv, including its blocking case with Signal, is the worked example, the work is to extend to more system calls, initially those the Microkit libraries use, and the proofs are described as almost complete for some motivating cases ([two interfaces for seL4 kernel verification](https://silentzero.ooo/wiki/sources/2026-sison-two-interfaces-sel4.html.md), §2).
- In a 2017 study of three verified distributed systems, most bugs lay at the seams: 11 of 16 lay in the shim between verified and unverified code and two in the specifications; no protocol bugs were found in them. Distributed systems, not kernels, and known here only through a blog summary of the paper ([an empirical study of bugs in formally verified distributed systems](https://silentzero.ooo/wiki/sources/2017-fonseca-empirical-study-correctness.html.md)).
- How far down a proof reaches differs. seL4's functional correctness is proved at C level for most verified configurations and at binary level for AArch32 ([seL4 Foundation: Verified Configurations](https://silentzero.ooo/wiki/sources/nd-sel4-verified-configurations.html.md)). [Rattle](https://silentzero.ooo/wiki/systems/rattle.html.md), a research preview of December 2026, proves user programs down to the bytes of an x86-64 Linux executable, on a model of x86 and Linux whose match with real systems is tested, not proved, and with a trusted front end and a proof checker days old ([Anthropic 2026e: Rattle (repository, research preview)](https://silentzero.ooo/wiki/sources/2026-anthropic-rattle.html.md)). Our reading: reaching the binary moves trust from the compiler to the machine model; it does not remove it.
- An outside author showed in December 2026 three programs that Rattle's parser, proved against its grammar, wrongly rejects, because the specification, in the author's view, says "something slightly different from what its authors probably meant" ([Three bugs in Anthropic's verified Rattle parser](https://silentzero.ooo/wiki/sources/2026-valauskas-bugs-verified-parser.html.md)). The case is about rejection, not about a false proof, but it repeats the point above about specifications.
- It means nothing if its hypotheses cannot all hold at once. Then the theorem is vacuously true, and only a witness, a state shown to satisfy them, rules this out. seL4 had such a case: three parts of the design-level invariant `invs'` contradicted each other from at least 2014 until November 2026, so the refinement theorem from the abstract specification to the C code held vacuously. No proof used the contradiction, and the fix deleted one unused part ([three specification bugs in seL4](https://silentzero.ooo/wiki/sources/2026-horowitz-three-specification-bugs.html.md); the project's account in ["The seL4 proofs are robust"](https://silentzero.ooo/wiki/sources/nd-sel4-news-proofs-robust.html.md)). Since December 2026 a proof on the l4v branch `master` shows that the end-to-end refinement relation for functional correctness is not empty. Whether the assumptions about machine operations are consistent is a separate step, still under way then ([making the seL4 proofs LLM-safe](https://silentzero.ooo/wiki/sources/2026-klein-llm-safe-sel4.html.md)).
- An assumption can fail in a verified configuration. On x86-64 the proof assumed that the C code for masking an interrupt line did what the model said; it did not for lines numbered 32 and above, and the bug was fixed in November 2026 ([three specification bugs in seL4](https://silentzero.ooo/wiki/sources/2026-horowitz-three-specification-bugs.html.md)).

## State for seL4, October 2026

Proved at C level for AArch32, AArch64, RISC-V and x86-64 in their verified configurations; at binary level for AArch32 ([seL4 Foundation: Verified Configurations](https://silentzero.ooo/wiki/sources/nd-sel4-verified-configurations.html.md)). For the MCS configuration, proved on RISC-V, announced June 2026 ([MCS functional-correctness proof completed on RISC-V](https://silentzero.ooo/wiki/sources/2026-sel4-functional-correctness-proof.html.md)).

## Open questions

- How much of a Silent Zero system beyond the kernel can be brought to this standard, and which parts stay tested or assumed. See [The kernel](https://silentzero.ooo/wiki/design/kernel.html.md).

## Sources

- ["The seL4 proofs are robust"](https://silentzero.ooo/wiki/sources/nd-sel4-news-proofs-robust.html.md)
- [an empirical study of bugs in formally verified distributed systems](https://silentzero.ooo/wiki/sources/2017-fonseca-empirical-study-correctness.html.md)
- [Anthropic 2026e: Rattle (repository, research preview)](https://silentzero.ooo/wiki/sources/2026-anthropic-rattle.html.md)
- [Formally Verified Software in the Real World](https://silentzero.ooo/wiki/sources/2018-klein-formally-verified-software.html.md)
- [making the seL4 proofs LLM-safe](https://silentzero.ooo/wiki/sources/2026-klein-llm-safe-sel4.html.md)
- [MCS functional-correctness proof completed on RISC-V](https://silentzero.ooo/wiki/sources/2026-sel4-functional-correctness-proof.html.md)
- [seL4 Foundation: Verified Configurations](https://silentzero.ooo/wiki/sources/nd-sel4-verified-configurations.html.md)
- [seL4, Formal Verification of an OS Kernel](https://silentzero.ooo/wiki/sources/2009-klein-sel4-formal-verification.html.md)
- [Three bugs in Anthropic's verified Rattle parser](https://silentzero.ooo/wiki/sources/2026-valauskas-bugs-verified-parser.html.md)
- [three specification bugs in seL4](https://silentzero.ooo/wiki/sources/2026-horowitz-three-specification-bugs.html.md)
- [two interfaces for seL4 kernel verification](https://silentzero.ooo/wiki/sources/2026-sison-two-interfaces-sel4.html.md)

## Related pages

- [The kernel](https://silentzero.ooo/wiki/design/kernel.html.md)
- [Reference monitor](https://silentzero.ooo/wiki/concepts/reference-monitor.html.md)
- [Safety certification](https://silentzero.ooo/wiki/concepts/safety-certification.html.md)
- [Rattle](https://silentzero.ooo/wiki/systems/rattle.html.md)
- [seL4](https://silentzero.ooo/wiki/systems/sel4.html.md)
- [binary verification of seL4 on RISC-V](https://silentzero.ooo/wiki/sources/2021-hensoldt-extended-trustworthiness-binary.html.md)
- [limitations on formal verification for AI safety](https://silentzero.ooo/wiki/sources/2024-dickson-limitations-formal-verification.html.md)
- [Neuro-symbolic proof generation for seL4](https://silentzero.ooo/wiki/sources/2026-he-neuro-symbolic-proof.html.md)
- [OSVBench](https://silentzero.ooo/wiki/sources/2025-li-osvbench-benchmarking-llms.html.md)
- [Robust Composition](https://silentzero.ooo/wiki/sources/2006-miller-robust-composition-towards.html.md)
- [seL4 Foundation: seL4 proofs and certification](https://silentzero.ooo/wiki/sources/nd-sel4-proofs-certification.html.md)
- [Trustworthy Systems n.d.: Proof Statistics](https://silentzero.ooo/wiki/sources/nd-trustworthy-proof-statistics.html.md)
- [Verifying Device Drivers with Pancake](https://silentzero.ooo/wiki/sources/2025-zhao-verifying-device-drivers.html.md)
