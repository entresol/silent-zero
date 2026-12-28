---
type: system
status: drafted
sources: [nd-rocq-about-rocq-prover, nd-rocq-core-language, 2026-wang-compcert4lean-porting-verified, 2026-kaashoek-extending-concurrent-separation, 2026-anthropic-llms-formal-verification]
short: Proof assistant, until 2025 called Coq
abbr: Coq
updated: 2026-12-28
---

# Rocq

A proof assistant, called Coq until version 9.0 of March 2025 ([[nd-rocq-about-rocq-prover]]). Tactics build a proof step by step, and a kernel, a type checker, verifies the result ([[nd-rocq-core-language]]). Older sources use the old name.

## What it carries

- **A verified compiler.** CompCert's verified core is about 149,000 lines of Rocq; it has since been ported to [[lean]] ([[2026-wang-compcert4lean-porting-verified]], §1).
- **A small kernel.** MIT proved the teaching kernel xv6 on its RISC-V binary in Rocq, with most of the proof written by agents ([[2026-kaashoek-extending-concurrent-separation]]; read in part). It is a neighbour to [[sel4]] on zOS's first architecture, for safety only.
- **Compiled libraries.** Claude wrote about 180 million lines of Rocq proving that 239 fuzzing entry points never crash on inputs up to 64 MB ([[2026-anthropic-llms-formal-verification]]).

## What has to be trusted

The kernel, described by the project as relatively small ([[nd-rocq-about-rocq-prover]]). The manual says that tactics may therefore contain bugs without harm ([[nd-rocq-core-language]]). The statement and the models it speaks about stay outside: in the xv6 work the trusted base is Rocq and the authors' model of the RISC-V system ([[2026-kaashoek-extending-concurrent-separation]]).

## Licence and code

LGPL 2.1, written in OCaml ([[nd-rocq-about-rocq-prover]]). Code at [github.com/rocq-prover/rocq](https://github.com/rocq-prover/rocq).

## Related

[[isabelle]], which holds the seL4 proofs, and [[lean]]. [[proof-automation]] covers agents that write Rocq proofs, [[memory-safe-code]] a tool that uses Rocq to check translations from C to Rust.

## Open questions

- Whether results in Rocq, such as the xv6 proof, can be used beside seL4's Isabelle proofs without a new seam between two logics. No source in the wiki answers it.
