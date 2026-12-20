---
type: concept
status: reviewed
sources: [2009-klein-sel4-formal-verification, 2018-klein-formally-verified-software, nd-sel4-verified-configurations, 2026-sel4-functional-correctness-proof, 2026-sison-two-interfaces-sel4, 2017-fonseca-empirical-study-correctness, nd-sel4-news-proofs-robust, 2026-anthropic-rattle, 2026-valauskas-bugs-verified-parser]
glossary: Functional correctness
updated: 2026-12-20
---

# Functional correctness

A program is functionally correct when every behaviour of its implementation is allowed by its specification. For [[sel4]] it is proved as refinement: the C code refines an abstract specification, so every property proved as a Hoare triple about the specification also holds for the code ([[2009-klein-sel4-formal-verification]], §2.3).

## What it gives and what it does not

- It rules out whole classes of bugs at once. For seL4 the proof implies that the kernel never crashes, never dereferences a null or misaligned pointer and that every system call terminates, under the proof's assumptions ([[2009-klein-sel4-formal-verification]], §4.5).
- It says nothing about whether the specification is what a user wants. The authors grant this point to "a cynic" and answer that the specification is simpler and more abstract than the code ([[2009-klein-sel4-formal-verification]], §4.5).
- It holds only under its assumptions: compiler, assembly, hardware, and for seL4 the boot code and cache and TLB maintenance ([[2009-klein-sel4-formal-verification]], §4.4, §4.5). Binary verification later removed the compiler from this list for ARMv7 ([[2018-klein-formally-verified-software]], §3.2).
- It is the base for security proofs. Properties proved as Hoare triples about the abstract specification carry over to the code through refinement, though "not all security properties can be" stated that way ([[2009-klein-sel4-formal-verification]], §2.3). Integrity and intransitive non-interference have been proved for seL4 ([[2018-klein-formally-verified-software]], §3.2); how confidentiality reaches the code is not explained in the wiki's sources.
- It has not been proved that seL4's abstract specification meets the Hoare triples that the English descriptions of system calls in the reference manual imply. The group works on it; Recv, including its blocking case with Signal, is the worked example, the work is to extend to more system calls, initially those the Microkit libraries use, and the proofs are described as almost complete for some motivating cases ([[2026-sison-two-interfaces-sel4]], §2).
- In a 2017 study of three verified distributed systems, most bugs lay at the seams: 11 of 16 lay in the shim between verified and unverified code and two in the specifications; no protocol bugs were found in them. Distributed systems, not kernels, and known here only through a blog summary of the paper ([[2017-fonseca-empirical-study-correctness]]).
- How far down a proof reaches differs. seL4's functional correctness is proved at C level for most verified configurations and at binary level for AArch32 ([[nd-sel4-verified-configurations]]). [[rattle]], a research preview of December 2026, proves user programs down to the bytes of an x86-64 Linux executable, on a model of x86 and Linux whose match with real systems is tested, not proved, and with a trusted front end and a proof checker days old ([[2026-anthropic-rattle]]). Our reading: reaching the binary moves trust from the compiler to the machine model; it does not remove it.
- An outside author showed in December 2026 three programs that Rattle's parser, proved against its grammar, wrongly rejects, because the specification, in the author's view, says "something slightly different from what its authors probably meant" ([[2026-valauskas-bugs-verified-parser]]). The case is about rejection, not about a false proof, but it repeats the point above about specifications.
- Our reading: the statement of the top-level theorem has to say something too. On 18 December 2026 the seL4 project reported, in answer to a blog post it does not name, that a theorem statement was vacuous, which it fixed without effect on the proofs' validity, and that it is now proving that vacuity cannot occur; this is the project's own account and the wiki has not seen the fix ([[nd-sel4-news-proofs-robust]]).

## State for seL4, October 2026

Proved at C level for AArch32, AArch64, RISC-V and x86-64 in their verified configurations; at binary level for AArch32 ([[nd-sel4-verified-configurations]]). For the MCS configuration, proved on RISC-V, announced June 2026 ([[2026-sel4-functional-correctness-proof]]).

## Open questions

- How much of a zOS system beyond the kernel can be brought to this standard, and which parts stay tested or assumed. See [[kernel]].
