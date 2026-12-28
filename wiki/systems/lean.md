---
type: system
status: drafted
sources: [2021-moura-lean-4-theorem, 2026-lean-fro-riemann-hypothesis, 2026-wang-compcert4lean-porting-verified, 2026-liao-llvm-translation-validation, 2026-deepmind-alphaproof-code, nd-lean-validating-proofs]
short: Proof assistant and programming language
updated: 2026-12-28
---

# Lean

A proof assistant that is also a functional programming language. Lean 4, released in 2021, is written in Lean itself ([[2021-moura-lean-4-theorem]]). Many of the machine-written proofs of 2026 in this wiki are in Lean.

## What it carries

- **Mathematics.** The library Mathlib, begun in 2017 ([[2021-moura-lean-4-theorem]], §1). In November 2026 the Lean FRO and the Mathlib Initiative certified a proof of the Riemann Hypothesis of 17 million lines ([[2026-lean-fro-riemann-hypothesis]]).
- **Compilers.** CompCert's verified core was ported from [[rocq]] in about six weeks by one expert directing agents ([[2026-wang-compcert4lean-porting-verified]]). Trivet has a model write Lean proofs that single LLVM transformations are correct ([[2026-liao-llvm-translation-validation]]).
- **Protocol code.** Google DeepMind reports over six million lines of Lean on Signal's protocol implementation, down to the compiled code ([[2026-deepmind-alphaproof-code]]; the post only).
- **A machine model.** The formal x86 model behind [[rattle]] is written in Lean and in [[antt]]. See [[rattle-x86-model]].

## What has to be trusted

Lean's documentation names three levels of checking. The strictest, `comparator`, compares the proved statement with a trusted one and can run the proof through several kernels, two of them verified ([[nd-lean-validating-proofs]]). It needs this because code inside a proof can add a theorem past the kernel, and the simpler check does not notice.

What no kernel decides is whether the statement is the intended one ([[nd-lean-validating-proofs]]). The first audit of the CompCert port found 1,091 theorem statements reduced to `True` that the build had accepted ([[2026-wang-compcert4lean-porting-verified]]).

## Licence and code

Apache 2.0, at [github.com/leanprover/lean4](https://github.com/leanprover/lean4) (GitHub's licence field, 28 December 2026).

## Related

[[isabelle]], which holds the seL4 proofs, and [[rocq]]. [[proof-automation]] and [[translation-validation]] cover the work with models.

## Open questions

- Whether zOS has a use for Lean. seL4's proofs are in [[isabelle]], and the wiki has no source on a proof about seL4 in Lean.
