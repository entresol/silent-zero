# Memory-safe code

> New code in Rust instead of C: Android’s memory-safety flaws below 20 % in 2025; a Rust microkernel without hardware isolation as a research rival; C-to-Rust translations checked by an agent-built proof; Rattle’s proved memory safety for a Rust dialect; the hardening rival to a verified base.

Concept · LLM reviewed · updated 2026-12-20 · 5 sources · https://silentzero.ooo/wiki/concepts/memory-safe-code.html

Writing new code in a language such as Rust that prevents memory errors, instead of C or C++. Google's Android team focuses on new and actively developed code ([Rust in Android](https://silentzero.ooo/wiki/sources/2025-vander-rust-android-move.html.md)). Our reading: this is the hardening route, and the paper names it as the case where Silent Zero may not be needed.

## State, December 2026

- Google reports for Android that memory-safety flaws fell below 20 per cent of all vulnerabilities in 2025, for the first time. Its Rust code shows about 0.2 such flaws per million lines against about 1,000 for its C and C++ code. The Rust figure rests on one near-miss in about 5 million lines. Medium and large Rust changes were rolled back about four times less often than C++ changes, and Rust changes spent about 25 per cent less time in review ([Rust in Android](https://silentzero.ooo/wiki/sources/2025-vander-rust-android-move.html.md)).
- The same post says memory-safe languages are one part of a defence in depth and that about 4 per cent of the Rust code sits in `unsafe` blocks, which the post says do not switch off most of Rust's safety checks ([Rust in Android](https://silentzero.ooo/wiki/sources/2025-vander-rust-android-move.html.md)).
- Rust in kernels: Android's 6.12 Linux kernel has Rust enabled and a first production Rust driver ([Rust in Android](https://silentzero.ooo/wiki/sources/2025-vander-rust-android-move.html.md)). KataOS put Rust on seL4 in 2022 ([KataOS](https://silentzero.ooo/wiki/systems/kataos.html.md)).
- Research kernels go further and replace hardware isolation between domains with the language. safeL4, a Rust microkernel announced for ASPLOS 2027, uses Rust object capabilities for isolation and reports primitives 1.91 times faster than seL4's on average (geometric mean) on a Raspberry Pi 3B+; legacy code still runs in hardware-isolated tasks. It trusts the Rust toolchain, `unsafe` code (15.1 per cent of its kernel) and DMA-capable devices, has no [IOMMU](https://silentzero.ooo/wiki/concepts/iommu.html.md) isolation yet, and is not described as formally verified ([safeL4, a Rust microkernel without hardware isolation between its domains](https://silentzero.ooo/wiki/sources/2026-xu-safel4-rethinking-safe.html.md)).
- AgentsOS, a from-scratch Rust kernel for agents on x86-64, confines the `unsafe` code of its own 173K lines to a 17.7K-line base layer and runs unmodified Linux binaries in a hardware ring-3 domain; generated code runs at kernel privilege after a verifier and software fault isolation. The authors scope it to one user or a cooperating team and rule out hostile tenants and hardware side channels ([AgentsOS](https://silentzero.ooo/wiki/sources/2026-qu-agentsos-bare-metal-rust.html.md)). Our reading: another case of the language doing the isolating, with no proof.
- Moving existing C to Rust is the other half of the route, and the authors of R2C2 say no existing translator has been formally verified. R2C2 checks single translations instead: an agent builds a Rocq proof that the Rust program refines the C program at the LLVM IR level, and Rocq checks it. On 519 small programs translated by a model it proved 486 and found three genuine errors, among them a length truncated to 32 bits; the programs average 13 lines, and the paper does not say whether any is driver or kernel code ([R2C2, checking C-to-Rust translations with proofs](https://silentzero.ooo/wiki/sources/2026-kim-translation-validation-llvm.html.md), §7.2; a preprint).
- A language can also prove memory safety instead of enforcing it. [Rattle](https://silentzero.ooo/wiki/systems/rattle.html.md), Anthropic's research preview of December 2026, has a Rust dialect in which ordinary Rust without contracts can get machine-checked memory-safety proofs, "often without manual proof effort", and its `unsafe` blocks are proved too; in that dialect overflow and out-of-bounds indexing panic, while in plain Rattle they become proof obligations instead of run-time checks (`rattle/docs/GUIDE.md`). The proofs are about the compiler's intermediate representation and reach x86-64 Linux executables only; the front end is trusted and known to miscompile, and heap safety rests on the standard library's contracts ([Anthropic 2026e: Rattle (repository, research preview)](https://silentzero.ooo/wiki/sources/2026-anthropic-rattle.html.md), `rattle/README.md`, `THREAT_MODEL_DETAILS.md`). Our reading: a third route between hardening and full proof, not yet usable outside Linux on x86-64.
- Memory safety is not a proof of the program's behaviour. [Verus](https://silentzero.ooo/wiki/systems/verus.html.md) proves properties of Rust code, and [Proof automation](https://silentzero.ooo/wiki/concepts/proof-automation.html.md) covers models that write such proofs.

## Related

[Landlock](https://silentzero.ooo/wiki/systems/landlock.html.md) and [PREEMPT_RT](https://silentzero.ooo/wiki/systems/preempt-rt.html.md) are the other hardening tools the wiki covers, for confinement and for timing.

## Open questions

- What the wiki's sources say about Rust in the mainline Linux kernel: none yet. News of its status is not read from a primary source.
- Whether hardening reaches what Silent Zero adds: authority for agents over data, credentials and tools, and a provable bound on timing. See [The broker](https://silentzero.ooo/wiki/design/broker.html.md) and [Real-time loops](https://silentzero.ooo/wiki/design/real-time-loops.html.md).

## Sources

- [AgentsOS](https://silentzero.ooo/wiki/sources/2026-qu-agentsos-bare-metal-rust.html.md)
- [Anthropic 2026e: Rattle (repository, research preview)](https://silentzero.ooo/wiki/sources/2026-anthropic-rattle.html.md)
- [R2C2, checking C-to-Rust translations with proofs](https://silentzero.ooo/wiki/sources/2026-kim-translation-validation-llvm.html.md)
- [Rust in Android](https://silentzero.ooo/wiki/sources/2025-vander-rust-android-move.html.md)
- [safeL4, a Rust microkernel without hardware isolation between its domains](https://silentzero.ooo/wiki/sources/2026-xu-safel4-rethinking-safe.html.md)

## Related pages

- [Real-time loops](https://silentzero.ooo/wiki/design/real-time-loops.html.md)
- [The broker](https://silentzero.ooo/wiki/design/broker.html.md)
- [IOMMU](https://silentzero.ooo/wiki/concepts/iommu.html.md)
- [Proof automation](https://silentzero.ooo/wiki/concepts/proof-automation.html.md)
- [KataOS](https://silentzero.ooo/wiki/systems/kataos.html.md)
- [Landlock](https://silentzero.ooo/wiki/systems/landlock.html.md)
- [PREEMPT_RT](https://silentzero.ooo/wiki/systems/preempt-rt.html.md)
- [Rattle](https://silentzero.ooo/wiki/systems/rattle.html.md)
- [Rocq](https://silentzero.ooo/wiki/systems/rocq.html.md)
- [Verus](https://silentzero.ooo/wiki/systems/verus.html.md)
- [Linux, soon to weigh 40 million lines of code](https://silentzero.ooo/wiki/sources/2025-leemhuis-zahlen-bitte-linux.html.md)
- [oreboot: the README](https://silentzero.ooo/wiki/sources/nd-oreboot.html.md)
