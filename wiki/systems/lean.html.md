# Lean

> Proof assistant and programming language: Mathlib, machine-written proofs of 2026, three levels of checking and what no kernel decides.

System · Draft · updated 2026-12-28 · 6 sources · https://silentzero.ooo/wiki/systems/lean.html

A proof assistant that is also a functional programming language. Lean 4, released in 2021, is written in Lean itself ([The Lean 4 Theorem Prover and Programming Language](https://silentzero.ooo/wiki/sources/2021-moura-lean-4-theorem.html.md)). Many of the machine-written proofs of 2026 in this wiki are in Lean.

## What it carries

- **Mathematics.** The library Mathlib, begun in 2017 ([The Lean 4 Theorem Prover and Programming Language](https://silentzero.ooo/wiki/sources/2021-moura-lean-4-theorem.html.md), §1). In November 2026 the Lean FRO and the Mathlib Initiative certified a proof of the Riemann Hypothesis of 17 million lines ([Lean verification of the Riemann Hypothesis](https://silentzero.ooo/wiki/sources/2026-lean-fro-riemann-hypothesis.html.md)).
- **Compilers.** CompCert's verified core was ported from [Rocq](https://silentzero.ooo/wiki/systems/rocq.html.md) in about six weeks by one expert directing agents ([CompCert4Lean](https://silentzero.ooo/wiki/sources/2026-wang-compcert4lean-porting-verified.html.md)). Trivet has a model write Lean proofs that single LLVM transformations are correct ([Trivet](https://silentzero.ooo/wiki/sources/2026-liao-llvm-translation-validation.html.md)).
- **Protocol code.** Google DeepMind reports over six million lines of Lean on Signal's protocol implementation, down to the compiled code ([Introducing AlphaProof Code](https://silentzero.ooo/wiki/sources/2026-deepmind-alphaproof-code.html.md); the post only).
- **A machine model.** The formal x86 model behind [Rattle](https://silentzero.ooo/wiki/systems/rattle.html.md) is written in Lean and in [AnTT](https://silentzero.ooo/wiki/systems/antt.html.md). See [Rattle's x86 model](https://silentzero.ooo/wiki/systems/rattle-x86-model.html.md).

## What has to be trusted

Lean's documentation names three levels of checking. The strictest, `comparator`, compares the proved statement with a trusted one and can run the proof through several kernels, two of them verified ([Lean (undated): Validating a Lean Proof](https://silentzero.ooo/wiki/sources/nd-lean-validating-proofs.html.md)). It needs this because code inside a proof can add a theorem past the kernel, and the simpler check does not notice.

What no kernel decides is whether the statement is the intended one ([Lean (undated): Validating a Lean Proof](https://silentzero.ooo/wiki/sources/nd-lean-validating-proofs.html.md)). The first audit of the CompCert port found 1,091 theorem statements reduced to `True` that the build had accepted ([CompCert4Lean](https://silentzero.ooo/wiki/sources/2026-wang-compcert4lean-porting-verified.html.md)).

## Licence and code

Apache 2.0, at [github.com/leanprover/lean4](https://github.com/leanprover/lean4) (GitHub's licence field, 28 December 2026).

## Related

[Isabelle](https://silentzero.ooo/wiki/systems/isabelle.html.md), which holds the seL4 proofs, and [Rocq](https://silentzero.ooo/wiki/systems/rocq.html.md). [Proof automation](https://silentzero.ooo/wiki/concepts/proof-automation.html.md) and [Translation validation](https://silentzero.ooo/wiki/concepts/translation-validation.html.md) cover the work with models.

## Open questions

- Whether Silent Zero has a use for Lean. seL4's proofs are in [Isabelle](https://silentzero.ooo/wiki/systems/isabelle.html.md), and the wiki has no source on a proof about seL4 in Lean.

## Sources

- [CompCert4Lean](https://silentzero.ooo/wiki/sources/2026-wang-compcert4lean-porting-verified.html.md)
- [Introducing AlphaProof Code](https://silentzero.ooo/wiki/sources/2026-deepmind-alphaproof-code.html.md)
- [Lean (undated): Validating a Lean Proof](https://silentzero.ooo/wiki/sources/nd-lean-validating-proofs.html.md)
- [Lean verification of the Riemann Hypothesis](https://silentzero.ooo/wiki/sources/2026-lean-fro-riemann-hypothesis.html.md)
- [The Lean 4 Theorem Prover and Programming Language](https://silentzero.ooo/wiki/sources/2021-moura-lean-4-theorem.html.md)
- [Trivet](https://silentzero.ooo/wiki/sources/2026-liao-llvm-translation-validation.html.md)

## Related pages

- [Proof automation](https://silentzero.ooo/wiki/concepts/proof-automation.html.md)
- [Translation validation](https://silentzero.ooo/wiki/concepts/translation-validation.html.md)
- [AnTT](https://silentzero.ooo/wiki/systems/antt.html.md)
- [Isabelle](https://silentzero.ooo/wiki/systems/isabelle.html.md)
- [Rattle](https://silentzero.ooo/wiki/systems/rattle.html.md)
- [Rattle's x86 model](https://silentzero.ooo/wiki/systems/rattle-x86-model.html.md)
- [Rocq](https://silentzero.ooo/wiki/systems/rocq.html.md)
- [Verus](https://silentzero.ooo/wiki/systems/verus.html.md)
