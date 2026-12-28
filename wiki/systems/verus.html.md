# Verus

> Verifier for Rust code with SMT solving; case studies, and a kernel (Atmosphere); AutoVerus writes proofs for it; a Verus-proved Python interpreter by Claude; Rattle’s debt to it; its soundness issues as AnTT counts them.

System · LLM reviewed · updated 2026-12-20 · 7 sources · https://silentzero.ooo/wiki/systems/verus.html

A verifier for Rust. The programmer writes specifications and proofs in Rust beside the code, and an SMT solver checks them; Rust's ownership types carry the memory reasoning ([Verus, a practical foundation for systems verification](https://silentzero.ooo/wiki/sources/2024-lattuada-verus-practical-foundation.html.md)).

## State, October 2026

The SOSP 2024 paper reports case studies: a page table, an allocator, a persistent log and ports of two earlier verified systems, 6.1K lines of code with 31K of proof. It says other groups used Verus for cluster-management controllers, a verified microkernel, a confidential-VM security module and to verify LLM-produced code ([Verus, a practical foundation for systems verification](https://silentzero.ooo/wiki/sources/2024-lattuada-verus-practical-foundation.html.md)). The SOSP 2025 paper on [Atmosphere](https://silentzero.ooo/wiki/systems/atmosphere.html.md) is the wiki's source on a kernel built with it (the Verus paper lists a verified microkernel among other users): 6K lines of code, 20.1K lines of proof, under 2.5 person-years, verification in under 20 seconds ([Atmosphere, practical verified kernels with Rust and Verus](https://silentzero.ooo/wiki/sources/2025-chen-atmosphere-practical-verified.html.md)). The wiki has no source on newer Verus releases.

## Beside other tools, 2026

- Anthropic's Frontier Red Team had Claude write an interpreter for a large subset of Python in Rust and prove in Verus that it follows CPython's semantics as an academic paper states them; on over 1.7 million random programs it matched CPython in 99.95 per cent of tests ([LLMs are making formal software verification feasible at a much larger scale](https://silentzero.ooo/wiki/sources/2026-anthropic-llms-formal-verification.html.md)).
- [Rattle](https://silentzero.ooo/wiki/systems/rattle.html.md), released by Anthropic in December 2026, cites Verus once in its related work, with Creusot, for one technique in its `LinkedList`, and its developers said they were "very influenced by the excellent work from verus and refinedrust" ([Anthropic 2026e: Rattle (repository, research preview)](https://silentzero.ooo/wiki/sources/2026-anthropic-rattle.html.md); ["Anthropic's Rattle Language"](https://silentzero.ooo/wiki/sources/2026-hn-anthropic-rattle-language.html.md)). Unlike Verus, Rattle forks Rust into a language of its own and writes its proofs in a separate proof assistant, [AnTT](https://silentzero.ooo/wiki/systems/antt.html.md).
- AnTT's overview counts "at least 97 issues labeled soundness" for Verus, specifications and tools among them, and notes that Verus's checker, with Z3 and rustc, is unverified code like AnTT's own main kernel; it adds that such counts "are no ranking" ([Anthropic 2026e: Rattle (repository, research preview)](https://silentzero.ooo/wiki/sources/2026-anthropic-rattle.html.md), `antt/docs/overview.md`).

## Licence and code

The paper says Verus, its artifact and its case studies are open source ([Verus, a practical foundation for systems verification](https://silentzero.ooo/wiki/sources/2024-lattuada-verus-practical-foundation.html.md), §1); the wiki's source does not name the licence.

## Related

[Proof automation](https://silentzero.ooo/wiki/concepts/proof-automation.html.md) for models that write proofs for tools like this one. AutoVerus, which writes Verus proofs, is described in [AutoVerus](https://silentzero.ooo/wiki/sources/2025-yang-autoverus-automated-proof.html.md). [Memory-safe code](https://silentzero.ooo/wiki/concepts/memory-safe-code.html.md) for the wider case for Rust. [Isabelle](https://silentzero.ooo/wiki/systems/isabelle.html.md), [Rocq](https://silentzero.ooo/wiki/systems/rocq.html.md) and [Lean](https://silentzero.ooo/wiki/systems/lean.html.md) check proofs written out by a person or a model.

## Open questions

- Whether Verus can carry seL4-sized components, such as the broker or a safety controller. [Atmosphere](https://silentzero.ooo/wiki/systems/atmosphere.html.md) is a feature-rich microkernel verified with it, under a big lock, and its paper describes no time budgets. See [The broker](https://silentzero.ooo/wiki/design/broker.html.md), [The safety path](https://silentzero.ooo/wiki/design/safety-path.html.md).

## Sources

- ["Anthropic's Rattle Language"](https://silentzero.ooo/wiki/sources/2026-hn-anthropic-rattle-language.html.md)
- [Anthropic 2026e: Rattle (repository, research preview)](https://silentzero.ooo/wiki/sources/2026-anthropic-rattle.html.md)
- [Atmosphere, practical verified kernels with Rust and Verus](https://silentzero.ooo/wiki/sources/2025-chen-atmosphere-practical-verified.html.md)
- [AutoVerus](https://silentzero.ooo/wiki/sources/2025-yang-autoverus-automated-proof.html.md)
- [LLMs are making formal software verification feasible at a much larger scale](https://silentzero.ooo/wiki/sources/2026-anthropic-llms-formal-verification.html.md)
- [Mars Research Group: the Atmosphere project page](https://silentzero.ooo/wiki/sources/nd-mars-research-atmosphere.html.md)
- [Verus, a practical foundation for systems verification](https://silentzero.ooo/wiki/sources/2024-lattuada-verus-practical-foundation.html.md)

## Related pages

- [The broker](https://silentzero.ooo/wiki/design/broker.html.md)
- [The safety path](https://silentzero.ooo/wiki/design/safety-path.html.md)
- [Memory-safe code](https://silentzero.ooo/wiki/concepts/memory-safe-code.html.md)
- [Proof automation](https://silentzero.ooo/wiki/concepts/proof-automation.html.md)
- [AnTT](https://silentzero.ooo/wiki/systems/antt.html.md)
- [Atmosphere](https://silentzero.ooo/wiki/systems/atmosphere.html.md)
- [Isabelle](https://silentzero.ooo/wiki/systems/isabelle.html.md)
- [Lean](https://silentzero.ooo/wiki/systems/lean.html.md)
- [Rattle](https://silentzero.ooo/wiki/systems/rattle.html.md)
- [Rocq](https://silentzero.ooo/wiki/systems/rocq.html.md)
- [AutoRocq](https://silentzero.ooo/wiki/sources/2025-tu-agentic-verification-software.html.md)
- [Rust in Android](https://silentzero.ooo/wiki/sources/2025-vander-rust-android-move.html.md)
- [Verifying Device Drivers with Pancake](https://silentzero.ooo/wiki/sources/2025-zhao-verifying-device-drivers.html.md)
