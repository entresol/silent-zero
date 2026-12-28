# Isabelle

> The proof assistant that checks the seL4 proofs: LCF approach, Isabelle/HOL, what a proof in it still assumes; not qualified for DO-178C as far as the seL4 Foundation knows.

System · Draft · updated 2026-12-28 · 6 sources · https://silentzero.ooo/wiki/systems/isabelle.html

A generic proof assistant: a person or a program writes the proof, and Isabelle checks it. Its most used form is Isabelle/HOL, for higher-order logic ([Isabelle (undated): What is Isabelle?](https://silentzero.ooo/wiki/sources/nd-isabelle-what-is-isabelle.html.md)). Silent Zero depends on it through [seL4](https://silentzero.ooo/wiki/systems/sel4.html.md), whose proofs are written in it.

## State, December 2026

The current release is Isabelle2026 of October 2026 ([Isabelle (undated): What is Isabelle?](https://silentzero.ooo/wiki/sources/nd-isabelle-what-is-isabelle.html.md)).

## What it carries

- **seL4.** The proof that seL4's C code refines its specification is in Isabelle/HOL, about 200,000 lines in 2009 ([seL4, Formal Verification of an OS Kernel](https://silentzero.ooo/wiki/sources/2009-klein-sel4-formal-verification.html.md), Table 1). The proofs are in the repository `seL4/l4v` ([seL4 Foundation: Verified Configurations](https://silentzero.ooo/wiki/sources/nd-sel4-verified-configurations.html.md)).
- **Boot.** A protocol for authenticating processors in multiprocessor secure boot is proved in it at the model level ([PA-Boot, a Formally Verified Authentication Protocol for Multiprocessor Secure Boot under Hardware Supply-chain Attacks](https://silentzero.ooo/wiki/sources/2022-zhang-pa-boot-formally.html.md)).

## What has to be trusted

Isabelle follows the LCF approach, so users can add their own proof procedures "without breaking system soundness" ([Isabelle (undated): What is Isabelle?](https://silentzero.ooo/wiki/sources/nd-isabelle-what-is-isabelle.html.md)). A proof can still say less than it seems to. The command `axiomatization` assumes any statement, and seL4's team is replacing its uses with `specification`, which demands a proof that the statement can be satisfied ([making the seL4 proofs LLM-safe](https://silentzero.ooo/wiki/sources/2026-klein-llm-safe-sel4.html.md)).

The seL4 Foundation says that, to its knowledge, Isabelle/HOL has not been qualified for a DO-178C certification ([seL4 Foundation: seL4 proofs and certification](https://silentzero.ooo/wiki/sources/nd-sel4-proofs-certification.html.md)). See [Safety certification](https://silentzero.ooo/wiki/concepts/safety-certification.html.md).

## Licence and code

Free, under several open-source licences, with the main code base under BSD-style terms. A large collection of proofs is in the Archive of Formal Proofs ([Isabelle (undated): What is Isabelle?](https://silentzero.ooo/wiki/sources/nd-isabelle-what-is-isabelle.html.md)).

## Related

[Rocq](https://silentzero.ooo/wiki/systems/rocq.html.md) and [Lean](https://silentzero.ooo/wiki/systems/lean.html.md) are the other two proof assistants the wiki's sources use most. [Proof automation](https://silentzero.ooo/wiki/concepts/proof-automation.html.md) covers models that write Isabelle proofs. [Verus](https://silentzero.ooo/wiki/systems/verus.html.md) takes another route, with an SMT solver.

## Open questions

- Which tool the proofs of the [The broker](https://silentzero.ooo/wiki/design/broker.html.md) and the [The safety path](https://silentzero.ooo/wiki/design/safety-path.html.md) would use. Our reading: Isabelle is the natural choice where a proof has to connect to seL4's, and nothing in the sources settles it.

## Sources

- [Isabelle (undated): What is Isabelle?](https://silentzero.ooo/wiki/sources/nd-isabelle-what-is-isabelle.html.md)
- [making the seL4 proofs LLM-safe](https://silentzero.ooo/wiki/sources/2026-klein-llm-safe-sel4.html.md)
- [PA-Boot, a Formally Verified Authentication Protocol for Multiprocessor Secure Boot under Hardware Supply-chain Attacks](https://silentzero.ooo/wiki/sources/2022-zhang-pa-boot-formally.html.md)
- [seL4 Foundation: seL4 proofs and certification](https://silentzero.ooo/wiki/sources/nd-sel4-proofs-certification.html.md)
- [seL4 Foundation: Verified Configurations](https://silentzero.ooo/wiki/sources/nd-sel4-verified-configurations.html.md)
- [seL4, Formal Verification of an OS Kernel](https://silentzero.ooo/wiki/sources/2009-klein-sel4-formal-verification.html.md)

## Related pages

- [The broker](https://silentzero.ooo/wiki/design/broker.html.md)
- [The kernel](https://silentzero.ooo/wiki/design/kernel.html.md)
- [The safety path](https://silentzero.ooo/wiki/design/safety-path.html.md)
- [Proof automation](https://silentzero.ooo/wiki/concepts/proof-automation.html.md)
- [Safety certification](https://silentzero.ooo/wiki/concepts/safety-certification.html.md)
- [AnTT](https://silentzero.ooo/wiki/systems/antt.html.md)
- [Lean](https://silentzero.ooo/wiki/systems/lean.html.md)
- [Rocq](https://silentzero.ooo/wiki/systems/rocq.html.md)
- [seL4](https://silentzero.ooo/wiki/systems/sel4.html.md)
- [Verus](https://silentzero.ooo/wiki/systems/verus.html.md)
