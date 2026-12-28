---
type: source
id: 2021-moura-lean-4-theorem
status: drafted
read: partial
kind: design
sources: [2021-moura-lean-4-theorem]
updated: 2026-12-28
---

# de Moura and Ullrich 2021: The Lean 4 Theorem Prover and Programming Language

Leonardo de Moura (Microsoft Research) and Sebastian Ullrich (Karlsruhe Institute of Technology), system description, CADE 2021. [PDF](https://lean-lang.org/papers/lean4.pdf). Read in part: the abstract, the introduction (§1), the start of §2 and the conclusion (§5).

## What it shows

- **What it is.** Lean 4 is a reimplementation of the Lean theorem prover in Lean itself, and "also an efficient functional programming language" (abstract). Its compiler produces C code (§1).
- **History.** The project started in 2013 on the Calculus of Inductive Constructions. The mathematical library mathlib began in 2017 with Lean 3 and had roughly half a million lines at the time of writing. Lean 4 was released at the beginning of 2021 (§1).
- **Extensible.** Users can change the parser, elaborator, tactics and code generator from within Lean (abstract).
- **What has to be trusted.** Lean has "a relatively small trusted kernel", and developments can be exported so that others can write their own checkers (§5).

## How

A system description by its authors, with examples.

## Limits

The parts read give no measurement of the kernel and no soundness argument. The paper is from 2021; newer facts need newer sources ([[nd-lean-validating-proofs]]).

## Against the wiki

- [[lean]]: the source for its design and history.

## For zOS

None directly. No `design/` page changes state.
