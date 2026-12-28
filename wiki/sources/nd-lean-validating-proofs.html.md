# Lean (undated): Validating a Lean Proof

> How to check a Lean proof one does not trust: axioms, comparator, several kernels, and what stays assumed. report, read in part.

Source · Draft · updated 2026-12-28 · https://silentzero.ooo/wiki/sources/nd-lean-validating-proofs.html

A section of the Lean language reference. [Section](https://lean-lang.org/doc/reference/latest/ValidatingProofs/). Read in part, as saved on 28 December 2026: everything up to the closing remarks on native evaluation. The page belongs to the documentation of a 4.38.0 release candidate.

## What it shows

- **What Lean cannot check.** "Lean can establish that a statement has been proven, but not whether it is the intended statement."
- **Honest and malicious proofs.** The page separates mistakes from attempts to mislead, and counts unreviewed AI-generated proofs among the malicious.
- **Three levels of checking.** The marks in the editor show that the kernel accepted a proof. `#print axioms` lists the axioms it rests on; three are standard, and `sorryAx` marks an unfinished proof. The strictest level, `comparator`, builds the proof in a sandbox, exports it, compares its statement with a trusted one and runs it through one or more kernels.
- **Why the second level is not enough.** In the page's own example a metaprogram adds a false theorem past the kernel, `#print axioms` reports no axioms, and `comparator` rejects it.
- **More than one kernel.** Lean ships its official kernel and two verified ones, con-leche and con-ron. Independent checkers can be added.
- **What stays assumed.** Among other things the soundness of Lean's logic, the comparator's plumbing and its sandbox, no bug shared by all checkers used, and a trusted statement that is not misleading.

## How

Documentation of the project's own software, with worked examples.

## Limits

The page describes checks and does not measure them. What exactly is proved about con-leche and con-ron it does not say in the part read; the Lean FRO describes it as a proof relative to set theory ([Lean verification of the Riemann Hypothesis](https://silentzero.ooo/wiki/sources/2026-lean-fro-riemann-hypothesis.html.md)).

## Against the wiki

- [Proof automation](https://silentzero.ooo/wiki/concepts/proof-automation.html.md): **extends**. The page's cases of statements weakened to pass, such as the 1,091 reduced to `True` in [CompCert4Lean](https://silentzero.ooo/wiki/sources/2026-wang-compcert4lean-porting-verified.html.md), are what comparing statements is meant to catch. The link is our reading.
- [making the seL4 proofs LLM-safe](https://silentzero.ooo/wiki/sources/2026-klein-llm-safe-sel4.html.md): related. seL4's team answers the same question for Isabelle, how to stay safe when the author of a proof is not trusted.

## For Silent Zero

Our reading: the list of what stays assumed fits the paper's rule to label every part. A proof is *proven* only relative to its statement, its axioms and its checker. No `design/` page changes state.

## Related pages

- [Proof automation](https://silentzero.ooo/wiki/concepts/proof-automation.html.md)
- [Lean](https://silentzero.ooo/wiki/systems/lean.html.md)
- [CompCert4Lean](https://silentzero.ooo/wiki/sources/2026-wang-compcert4lean-porting-verified.html.md)
- [Lean verification of the Riemann Hypothesis](https://silentzero.ooo/wiki/sources/2026-lean-fro-riemann-hypothesis.html.md)
- [making the seL4 proofs LLM-safe](https://silentzero.ooo/wiki/sources/2026-klein-llm-safe-sel4.html.md)
- [The Lean 4 Theorem Prover and Programming Language](https://silentzero.ooo/wiki/sources/2021-moura-lean-4-theorem.html.md)
