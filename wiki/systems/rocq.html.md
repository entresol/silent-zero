# Rocq

> The proof assistant called Coq until 2025: a small kernel checks what tactics build; CompCert, the xv6 kernel proof, Claude’s proofs about compiled libraries.

System · Draft · updated 2026-12-28 · 5 sources · https://silentzero.ooo/wiki/systems/rocq.html

A proof assistant, called Coq until version 9.0 of March 2025 ([Rocq (undated): About The Rocq Prover](https://silentzero.ooo/wiki/sources/nd-rocq-about-rocq-prover.html.md)). Tactics build a proof step by step, and a kernel, a type checker, verifies the result ([Rocq 9.0 (undated): Reference manual, Core language](https://silentzero.ooo/wiki/sources/nd-rocq-core-language.html.md)). Older sources use the old name.

## What it carries

- **A verified compiler.** CompCert's verified core is about 149,000 lines of Rocq; it has since been ported to [Lean](https://silentzero.ooo/wiki/systems/lean.html.md) ([CompCert4Lean](https://silentzero.ooo/wiki/sources/2026-wang-compcert4lean-porting-verified.html.md), §1).
- **A small kernel.** MIT proved the teaching kernel xv6 on its RISC-V binary in Rocq, with most of the proof written by agents ([MachCSL, the xv6 kernel proved on RISC-V with AI agents](https://silentzero.ooo/wiki/sources/2026-kaashoek-extending-concurrent-separation.html.md); read in part). It is a neighbour to [seL4](https://silentzero.ooo/wiki/systems/sel4.html.md) on Silent Zero's first architecture, for safety only.
- **Compiled libraries.** Claude wrote about 180 million lines of Rocq proving that 239 fuzzing entry points never crash on inputs up to 64 MB ([LLMs are making formal software verification feasible at a much larger scale](https://silentzero.ooo/wiki/sources/2026-anthropic-llms-formal-verification.html.md)).

## What has to be trusted

The kernel, described by the project as relatively small ([Rocq (undated): About The Rocq Prover](https://silentzero.ooo/wiki/sources/nd-rocq-about-rocq-prover.html.md)). The manual says that tactics may therefore contain bugs without harm ([Rocq 9.0 (undated): Reference manual, Core language](https://silentzero.ooo/wiki/sources/nd-rocq-core-language.html.md)). The statement and the models it speaks about stay outside: in the xv6 work the trusted base is Rocq and the authors' model of the RISC-V system ([MachCSL, the xv6 kernel proved on RISC-V with AI agents](https://silentzero.ooo/wiki/sources/2026-kaashoek-extending-concurrent-separation.html.md)).

## Licence and code

LGPL 2.1, written in OCaml ([Rocq (undated): About The Rocq Prover](https://silentzero.ooo/wiki/sources/nd-rocq-about-rocq-prover.html.md)). Code at [github.com/rocq-prover/rocq](https://github.com/rocq-prover/rocq).

## Related

[Isabelle](https://silentzero.ooo/wiki/systems/isabelle.html.md), which holds the seL4 proofs, and [Lean](https://silentzero.ooo/wiki/systems/lean.html.md). [Proof automation](https://silentzero.ooo/wiki/concepts/proof-automation.html.md) covers agents that write Rocq proofs, [Memory-safe code](https://silentzero.ooo/wiki/concepts/memory-safe-code.html.md) a tool that uses Rocq to check translations from C to Rust.

## Open questions

- Whether results in Rocq, such as the xv6 proof, can be used beside seL4's Isabelle proofs without a new seam between two logics. No source in the wiki answers it.

## Sources

- [CompCert4Lean](https://silentzero.ooo/wiki/sources/2026-wang-compcert4lean-porting-verified.html.md)
- [LLMs are making formal software verification feasible at a much larger scale](https://silentzero.ooo/wiki/sources/2026-anthropic-llms-formal-verification.html.md)
- [MachCSL, the xv6 kernel proved on RISC-V with AI agents](https://silentzero.ooo/wiki/sources/2026-kaashoek-extending-concurrent-separation.html.md)
- [Rocq (undated): About The Rocq Prover](https://silentzero.ooo/wiki/sources/nd-rocq-about-rocq-prover.html.md)
- [Rocq 9.0 (undated): Reference manual, Core language](https://silentzero.ooo/wiki/sources/nd-rocq-core-language.html.md)

## Related pages

- [Memory-safe code](https://silentzero.ooo/wiki/concepts/memory-safe-code.html.md)
- [Proof automation](https://silentzero.ooo/wiki/concepts/proof-automation.html.md)
- [Isabelle](https://silentzero.ooo/wiki/systems/isabelle.html.md)
- [Lean](https://silentzero.ooo/wiki/systems/lean.html.md)
- [seL4](https://silentzero.ooo/wiki/systems/sel4.html.md)
- [Verus](https://silentzero.ooo/wiki/systems/verus.html.md)
