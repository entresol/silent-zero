# Rattle's x86 model

> A formal model of x86 and Linux processes in Lean and AnTT; Linux boots on it; tested on server chips, not proved; no device memory.

System · LLM reviewed · updated 2026-12-20 · 3 sources · https://silentzero.ooo/wiki/systems/rattle-x86-model.html

A formal model of x86 processors and of Linux processes, written in Lean and in [AnTT](https://silentzero.ooo/wiki/systems/antt.html.md) and published with [Rattle](https://silentzero.ooo/wiki/systems/rattle.html.md) (committed on 17 December 2026, public by 18 December). Rattle's proofs end at this model. Lean is "the source of truth"; the AnTT version has "the same files and names" with listed exceptions, and Rattle assumes the two are equivalent. That real systems behave as the model says "is tested, not proved" ([Anthropic 2026e: Rattle (repository, research preview)](https://silentzero.ooo/wiki/sources/2026-anthropic-rattle.html.md), `x86-model/README.md`, `x86-model/x86/README.md`; `rattle/docs/THREAT_MODEL.md`).

## Licence and code

Apache License 2.0 with the rest of the repository, in the folder `x86-model/` of [github.com/anthropics/rattle](https://github.com/anthropics/rattle); the repository's notice names Intel XED among the works that `x86-model/x86` draws on. It builds with Lean through elan; the runner needs x86-64 Linux (`x86-model/README.md`). A research preview like the rest.

## What it covers

- **The machine** (`x86`): decoder, encoder, instructions, memory order, paging, interrupts and virtual machines. The claim covers Intel processors from Haswell and AMD processors from Zen, bare or virtual, with exceptions (`x86/docs/CLAIM.md`, "Scope").
- **Linux processes** (`x86-user`): an interface for user programs, read from the stable releases 6.18.63 to 6.18.66; "No release is claimed to match" (`x86-user/docs/CLAIM.md`).
- **A runner** (`x86-run`) that executes binaries on the model and boots Linux, and **a small verified compiler** (`x86-demo`), both in Lean only.

On the model, Linux 7.0 boots from reset to a shell on four processors in 52 million steps, about 9 minutes on an Intel Sapphire Rapids server; the same kernel boots a second Linux in a virtual machine; Doom, GCC, OpenJDK with its JIT compilers, nginx over TLS 1.3, CPython with NumPy and Lean run as processes (`x86-examples/README.md`). The boot runs the whole machine, with the loader, clocks and devices outside it.

## How it is validated

"Heavy red-teaming by Claude, as well as large amounts of fuzz testing on real hardware" (`x86-model/README.md`, "Validation"). The claim documents say what that shows and what it does not.

- **Tested, not proved.** "The tests on chips ran on server parts only and left out the newest extensions. They are not part of this repository, whose checks miss most wrong results of instructions." Haswell, Broadwell, small cores and client parts were never tested (`x86/docs/CLAIM.md`).
- **Not free of errors.** "Like any model of this size it has bugs and lacks cases, and the claim is false where one shows."
- **One-sided.** The model also allows runs that no chip has.
- **Silent on side channels:** nothing of timing, caches, power or speculation.
- **Ends where an assumption fails.** Assumptions A1 to A49 "are stronger than the manuals, and set aside machine checks, system management mode and chip bugs. A process can aim at these rows to end the claim, so it does not show that a kernel confines hostile code."
- **Not modelled:** device memory, so neither the xAPIC nor the I/O APIC, and code that changes without serialising, where a processor counts as stuck. The claim is "Not enough for stock Linux" and "Not enough to confine a guest" (`x86/README.md`; `x86/docs/CLAIM.md`, "Main limits").
- **The Linux model** was tested against builds of 6.18.63 and 6.18.66, "often on an emulated processor"; the tests skip "about half of the programs with threads", and in larger runs the model refused some traces, "A few have no known cause" (`x86-user/docs/CLAIM.md`, "Linux itself").
- **The examples are weak tests.** On copies of the model with rules broken on purpose, "many runs still passed. None noticed when arithmetic never set the parity flag." No example exercises memory order (`x86-examples/README.md`).

## Where it comes from

The acknowledgments name the Intel and AMD manuals, synthesis from experimental data "similar to Stratified Synthesis" (Heule et al., PLDI 2016) and the x86-TSO memory model (Sewell et al.) as its base (README). In October 2026 Anthropic's Frontier Red Team reported proving the Linux kernel's zlib at the x86 binary level with "Claude-generated (and heavily tested) formal semantics of the x86 ISA", which single-stepping had shown able to boot an Ubuntu userspace, and said generating them found "hundreds of mistakes in the official reference documentation" ([LLMs are making formal software verification feasible at a much larger scale](https://silentzero.ooo/wiki/sources/2026-anthropic-llms-formal-verification.html.md), footnote 7). Our reading: probably an earlier form of this model; neither source says so. Asked why x86 and not an architecture with an existing model, a developer answered that they "just wanted to pick one for the research preview" and hoped the model would help other languages' formalisation projects (["Anthropic's Rattle Language"](https://silentzero.ooo/wiki/sources/2026-hn-anthropic-rattle-language.html.md)).

## For Silent Zero

Our reading: the model is x86 only, and Silent Zero starts on 64-bit RISC-V. Its system-level parts, paging, interrupts, multiprocessor start and virtual machines, are what a kernel proof would rest on, but it models no device memory, and its claim says it does not show that a kernel confines hostile code. The repository's Markdown documents do not mention seL4, and the repository contains no Arm or RISC-V model (our search of the clone).

## Open questions

- Whether the chip tests will be published, and whether anyone outside Anthropic reruns them.
- Whether a RISC-V or Arm model will follow; the thread names none.

## Sources

- ["Anthropic's Rattle Language"](https://silentzero.ooo/wiki/sources/2026-hn-anthropic-rattle-language.html.md)
- [Anthropic 2026e: Rattle (repository, research preview)](https://silentzero.ooo/wiki/sources/2026-anthropic-rattle.html.md)
- [LLMs are making formal software verification feasible at a much larger scale](https://silentzero.ooo/wiki/sources/2026-anthropic-llms-formal-verification.html.md)

## Related pages

- [Proof automation](https://silentzero.ooo/wiki/concepts/proof-automation.html.md)
- [AnTT](https://silentzero.ooo/wiki/systems/antt.html.md)
- [Lean](https://silentzero.ooo/wiki/systems/lean.html.md)
- [Rattle](https://silentzero.ooo/wiki/systems/rattle.html.md)
