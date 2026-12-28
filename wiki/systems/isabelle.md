---
type: system
status: drafted
sources: [nd-isabelle-what-is-isabelle, 2009-klein-sel4-formal-verification, nd-sel4-verified-configurations, 2022-zhang-pa-boot-formally, 2026-klein-llm-safe-sel4, nd-sel4-proofs-certification]
short: Proof assistant behind the seL4 proofs
updated: 2026-12-28
---

# Isabelle

A generic proof assistant: a person or a program writes the proof, and Isabelle checks it. Its most used form is Isabelle/HOL, for higher-order logic ([[nd-isabelle-what-is-isabelle]]). zOS depends on it through [[sel4]], whose proofs are written in it.

## State, December 2026

The current release is Isabelle2026 of October 2026 ([[nd-isabelle-what-is-isabelle]]).

## What it carries

- **seL4.** The proof that seL4's C code refines its specification is in Isabelle/HOL, about 200,000 lines in 2009 ([[2009-klein-sel4-formal-verification]], Table 1). The proofs are in the repository `seL4/l4v` ([[nd-sel4-verified-configurations]]).
- **Boot.** A protocol for authenticating processors in multiprocessor secure boot is proved in it at the model level ([[2022-zhang-pa-boot-formally]]).

## What has to be trusted

Isabelle follows the LCF approach, so users can add their own proof procedures "without breaking system soundness" ([[nd-isabelle-what-is-isabelle]]). A proof can still say less than it seems to. The command `axiomatization` assumes any statement, and seL4's team is replacing its uses with `specification`, which demands a proof that the statement can be satisfied ([[2026-klein-llm-safe-sel4]]).

The seL4 Foundation says that, to its knowledge, Isabelle/HOL has not been qualified for a DO-178C certification ([[nd-sel4-proofs-certification]]). See [[safety-certification]].

## Licence and code

Free, under several open-source licences, with the main code base under BSD-style terms. A large collection of proofs is in the Archive of Formal Proofs ([[nd-isabelle-what-is-isabelle]]).

## Related

[[rocq]] and [[lean]] are the other two proof assistants the wiki's sources use most. [[proof-automation]] covers models that write Isabelle proofs. [[verus]] takes another route, with an SMT solver.

## Open questions

- Which tool the proofs of the [[broker]] and the [[safety-path]] would use. Our reading: Isabelle is the natural choice where a proof has to connect to seL4's, and nothing in the sources settles it.
