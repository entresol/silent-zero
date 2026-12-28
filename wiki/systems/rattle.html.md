# Rattle

> Anthropic’s Rust-like language whose contracts are proved down to x86-64 Linux executables: what is proved, trusted and assumed, known holes, preliminary benchmarks, where it comes from, what it could and cannot mean for Silent Zero; research preview, not maintained.

System · LLM reviewed · updated 2026-12-20 · 9 sources · https://silentzero.ooo/wiki/systems/rattle.html

A Rust-like systems language from Anthropic in which functions carry contracts and every program is proved against them, down to an x86-64 Linux executable. The contracts and proofs are written in [AnTT](https://silentzero.ooo/wiki/systems/antt.html.md), and the proofs end at a formal model of x86 and Linux, [Rattle's x86 model](https://silentzero.ooo/wiki/systems/rattle-x86-model.html.md). Anthropic published it as a research preview, committed on 17 December 2026 and public by 18 December (["Anthropic's Rattle Language"](https://silentzero.ooo/wiki/sources/2026-hn-anthropic-rattle-language.html.md)): "Not maintained and not accepting contributions", and "not security audited" ([Anthropic 2026e: Rattle (repository, research preview)](https://silentzero.ooo/wiki/sources/2026-anthropic-rattle.html.md), README).

## Licence and code

Apache License 2.0, "Copyright 2026 Anthropic PBC", in the folder `rattle/` of [github.com/anthropics/rattle](https://github.com/anthropics/rattle), released as one commit (`3237c1496`). Files ported from others carry their own notices. The compiler is written in Rattle and bootstrapped from AnTT; it runs only on x86-64 Linux ([Anthropic 2026e: Rattle (repository, research preview)](https://silentzero.ooo/wiki/sources/2026-anthropic-rattle.html.md), `rattle/README.md`).

## How it works

- **Contracts.** A function states `requires` and `ensures` clauses in AnTT. The compiler turns each function into proof obligations, discharges the routine ones from the borrow checker and leaves the rest to a tactic or a proof by hand. `unsafe` blocks are proved too, "so a verified program without foreign code has no undefined behavior" (`rattle/README.md`).
- **Proofs about MIR.** MIR, the compiler's intermediate representation, has formal semantics. The proofs are about MIR, and each backend proves that the executable keeps MIR's behaviour. The front end, which turns source into MIR, is trusted, because the surface language has no defined semantics (README, "Overview").
- **A Rust dialect.** Ordinary Rust without contracts can be proved memory safe, "often without manual proof effort" (`rattle/README.md`). In that dialect overflow and out-of-bounds indexing panic. Plain Rattle differs from Rust more: types are linear unless they implement `Drop`, panics abort, overflow and out-of-bounds indexing are proof obligations instead of run-time checks, and parts of Rust are missing (`rattle/docs/GUIDE.md`).

## Proved, tested, trusted

| Claim | State in the repository's words | Where |
| --- | --- | --- |
| No undefined behaviour for any input and thread schedule; `main`'s contract holds; termination if `main` is total, no thread starves and Linux answers the runtime | proved, "assuming that the trusted base is correct" | `THREAT_MODEL.md` |
| The executable keeps MIR's behaviour | proved for each backend, for programs without foreign code | `rattle/README.md`; O3 README |
| The front end lowers source to MIR correctly | trusted; it "silently miscompiles some programs" | `THREAT_MODEL.md` |
| AnTT accepts only true statements | trusted: kernel, elaborator and cache; "no person has read the kernel line by line" | `THREAT_MODEL.md`; see [AnTT](https://silentzero.ooo/wiki/systems/antt.html.md) |
| The x86 and Linux models match real systems | Lean version tested, "often on an emulated processor"; the AnTT version assumed equal | `THREAT_MODEL.md`; see [Rattle's x86 model](https://silentzero.ooo/wiki/systems/rattle-x86-model.html.md) |
| The `rattle` executable | not verified: it links AnTT and musl; the backend's source is verified | `rattle/README.md` |
| Bazel, its rules, caches and SHA-256 | trusted | `THREAT_MODEL.md` |
| Heap overflow, use after free, double free | ruled out by the standard library's contracts, which are trusted, not by MIR, which has no aliasing rules | `THREAT_MODEL_DETAILS.md` |

The borrow checker and the proof generator are not trusted, since AnTT checks what they produce. A recheck path checks a verdict with AnTT alone and compiles the proved MIR with a small verified bootstrap backend, only for claims at the lowest level and programs with no `async` code, `asm fn` or foreign function (`rattle/README.md`; `rattle/bootstrap/recheck/README.md`).

**Not claimed.** A verified program may still abort for want of stack, heap or threads, and the backend's theorem "allows a stack overflow at any call", so "a program that overflows its stack immediately satisfies any contract" (`THREAT_MODEL.md`). The repository makes "no claims about time, memory usage or side channels". A contract about IO describes system calls, not what ends up on disk. MIR's semantics model no device memory and no interrupts, no volatile accesses, no signal handlers and no progress of a program that never ends (`rattle/logic/semantics/README.md`, "Not modeled"). Wake-ups are proved only for locks with a level, so "a lost wake" in the standard library's plain locks "could hang" a program that is not proved total (`THREAT_MODEL_DETAILS.md`, "What isn't claimed").

**Known holes.** Stale caches let the team verify a false contract by running the prover's steps by hand, with no such way known under Bazel, and a contrived custom axiom did so "including under Bazel"; editing a file during a build can give a verdict for its earlier text; a contract can say less than it appears to; a library that builds can still have a false contract. In December 2026 AI agents audited nearly all of the Rattle tree, though not AnTT or the machine model. They found no miscompilation in a proved build's backend for programs without foreign code, and they found "about 40 bugs in the front end, about ten in our support for foreign code, and over a dozen more ways for a contract to mislead"; some are still open (`THREAT_MODEL.md`; `THREAT_MODEL_DETAILS.md`, "How it has been tested").

## Benchmarks and their conditions

- **zlib.** Decompression of 42 held-out public files, raw format, warm process, on an AMD EPYC 9R45 (Zen 5): 1,880 MiB/s for the two faster Rattle versions (slowest to fastest repeat about 1,800 to 1,980), 1,179 for libdeflate, 1,014 for a Rattle translation of the lean-zip algorithm, 369 for lean-zip itself (plot in the zlib README). The README calls this "preliminary", tuned on that one processor, and without streaming or preset dictionaries; "The goal is not to release a better `zlib`."
- **Ray tracer.** Against a vectorised C++ renderer on Intel Embree 4.4: 0.9 to 1.0 times as long on scenes with millions of shapes, 1.2 to 1.6 times on small ones; the BVH build alone takes four to five times as long on the large scenes. Measured on 12 vCPUs of a shared Ice Lake Xeon, ratios varying by about 10 per cent, with "an earlier version of the compiler", and the benchmark is not in the repository (ray tracer README).
- **Compile speed.** "10x faster debug builds than Rust" and under 100 ms from edit to binary are aims; the documents read report no measurement. The O3 backend's claim to be "competitive with LLVM O3" rests on the zlib benchmark alone, by its README.

## Where it comes from

**What it says it builds on.** Rust for syntax, type system, MIR and standard library, Polonius for the borrow checker; Iris, RustBelt and its successors (RustHornBelt, RefinedRust, Nola) for the program logic; MiniRust, Miri and interaction trees for MIR's semantics; CompCert, Concurrent CompCert and Cho et al. 2022 for the backend proofs; Cartesian cubical type theory for AnTT; Intel's and AMD's manuals, experimental synthesis after Stratified Synthesis, and x86-TSO for the machine (README, "Acknowledgments"). Its notice names "the earlier Rattle", "a toolchain of ours that isn't released", as the origin of parts of the code, and AnTT's overview says its figures on Rattle "come from an earlier, unpublished version" ([Anthropic 2026e: Rattle (repository, research preview)](https://silentzero.ooo/wiki/sources/2026-anthropic-rattle.html.md)).

**What came before it in public.** On 22 October 2026 Anthropic's Frontier Red Team and Theorem reported Claude-written Rocq proofs that 239 fuzzing entry points in 123 open-source libraries never crash on inputs up to 64 MB, proved on compiled RISC-V binaries under a model of Linux processes. The same post reports a proof that the Linux kernel's zlib meets a Claude-written specification of RFC 1950, at the x86 binary level, "using Claude-generated (and heavily tested) formal semantics of the x86 ISA", and calls "generating accurate semantics for x86" a step toward closing the gap between its RISC-V model and deployed systems ([LLMs are making formal software verification feasible at a much larger scale](https://silentzero.ooo/wiki/sources/2026-anthropic-llms-formal-verification.html.md)). On 30 October the seL4 Foundation thanked Anthropic for reporting a number of the issues fixed in release 17.0.0, a release that fixed issues in unverified configurations and audited code outside the proofs' scope ([seL4 Foundation: the news page, January to October 2026](https://silentzero.ooo/wiki/sources/2026-sel4-sel4-16-0.html.md)).

**What else happened in the same weeks.** Google DeepMind announced AlphaProof Code on 10 November: agents wrote over six million lines of Lean proving security properties of Signal's protocol implementation, with human experts reviewing every specification ([Introducing AlphaProof Code](https://silentzero.ooo/wiki/sources/2026-deepmind-alphaproof-code.html.md)). On 21 November the Lean FRO and the Mathlib Initiative certified a 17-million-line Lean proof of the Riemann Hypothesis released by Levent Alpöge ([Lean verification of the Riemann Hypothesis](https://silentzero.ooo/wiki/sources/2026-lean-fro-riemann-hypothesis.html.md)); AnTT's demo translates a Lean proof of the Generalized Riemann Hypothesis from the repository `lsernau/grh-lean`, which credits the proof to Alpöge "with Claude"; the Lean FRO's statement names no repository, so how the two relate is not stated in either source (see [AnTT](https://silentzero.ooo/wiki/systems/antt.html.md)). On 18 December the seL4 project answered a blog post that had found, with language models, a vacuous top-level theorem statement in its proofs (["The seL4 proofs are robust"](https://silentzero.ooo/wiki/sources/nd-sel4-news-proofs-robust.html.md)); the item does not name the post. Horowitz and Dodds of Oath Technologies report such a vacuous invariant in "Three Specification Bugs in a Verified Microkernel" (December 2026, [three specification bugs in seL4](https://silentzero.ooo/wiki/sources/2026-horowitz-three-specification-bugs.html.md)), found "with help from AI coding agents (Claude Code and Codex)"; it does not mention Rattle. Our reading: it is probably the post the item answers.

**Reception in its first days.** The main Hacker News thread reached 808 points; its critics asked why a new language rather than Lean, why x86 rather than an architecture that already has a formal model, such as Arm or RISC-V, and whether an AI-written proof assistant can be a root of trust, and said the backend's assumptions were hard to evaluate. The developers answered that the release is "a research artifact" to share ideas and gather feedback, that x86 was picked "for the research preview", and that a second AnTT kernel was proved correct with Aeneas, a proof not released; the repository states the narrower result, that axiom-free definitions its rules accept include no proof of false, with the code around the rules not covered ([Anthropic 2026e: Rattle (repository, research preview)](https://silentzero.ooo/wiki/sources/2026-anthropic-rattle.html.md), `antt/README.md`, footnote 5) (["Anthropic's Rattle Language"](https://silentzero.ooo/wiki/sources/2026-hn-anthropic-rattle-language.html.md)). On 19 December Valauskas published three programs that Rattle's parser, proved against its grammar, rejects although near-identical ones pass, and drew the lesson that a proof shows a parser meets its specification, not that the specification says what its authors meant ([Three bugs in Anthropic's verified Rattle parser](https://silentzero.ooo/wiki/sources/2026-valauskas-bugs-verified-parser.html.md)).

Our reading: Rattle did not come from nothing. The repository names decades of published work as its base and an unreleased predecessor as its origin, and Anthropic's October post shows the same approach, an agent proving compiled binaries against a machine model (Theorem's for RISC-V, Claude-generated for x86), two months earlier. How the two efforts relate inside Anthropic is not published. Its foundations differ in age. The design follows a long, peer-reviewed line (RustBelt, CompCert, cubical type theory), while the artifacts are new, largely agent-written and unreviewed from outside, with AnTT's kernels days old. The correlation with AlphaProof Code, the Lean proofs and the seL4 findings is one of timing and method, AI agents writing machine-checked proofs at scale in autumn 2026; no source links them causally.

## For Silent Zero

Our reading, not a decision: Rattle could matter to Silent Zero in three ways and cannot today in several others.

- **It cannot carry any Silent Zero part today.** Silent Zero runs seL4 with MCS on 64-bit RISC-V; Rattle proves single user processes on x86-64 Linux. It has no freestanding target, and its README says kernel work "needs a freestanding target, model of the hardware, and assembly stubs". Its MIR models no device memory or interrupts, which rules out the [Drivers](https://silentzero.ooo/wiki/design/drivers.html.md); it proves nothing about time, and no progress for programs that never end, which rules out the [Real-time loops](https://silentzero.ooo/wiki/design/real-time-loops.html.md) and the [The safety path](https://silentzero.ooo/wiki/design/safety-path.html.md); and its trusted base includes a proof checker days old. By the paper's own rule, a part built on it today would be *assumed*, not *proven*.
- **It is a data point for the paper's Section 2.3,** that proving correctness is getting cheaper, together with the October post and AlphaProof Code, with every hedge the sources give.
- **The [The broker](https://silentzero.ooo/wiki/design/broker.html.md) is the closest fit in kind**: pure logic, functional contracts, a lease consumed once, which matches linear types. But the broker runs as a seL4 component, where Rattle has no target.
- **Its documents show a format** the paper's labelling rule could learn from: what a verdict guarantees, what is trusted, known holes, how it was tested, each listed.

What would change this reading: a freestanding or RISC-V target, a model of device memory and interrupts, an outside audit or second checker for AnTT, and published proofs for its second kernel.

## Open questions

- Whether "not maintained" in the README or the developers' "my team is very committed to rattle" and "we'll hopefully have more to share soon" in the thread describes the project's future; neither source settles it.
- Whether anyone outside Anthropic reproduces the bootstrap, the benchmarks or AnTT's verdicts.
- Whether the kernel-development question in the README leads to a freestanding target, and on which architecture.

## Sources

- ["Anthropic's Rattle Language"](https://silentzero.ooo/wiki/sources/2026-hn-anthropic-rattle-language.html.md)
- ["The seL4 proofs are robust"](https://silentzero.ooo/wiki/sources/nd-sel4-news-proofs-robust.html.md)
- [Anthropic 2026e: Rattle (repository, research preview)](https://silentzero.ooo/wiki/sources/2026-anthropic-rattle.html.md)
- [Introducing AlphaProof Code](https://silentzero.ooo/wiki/sources/2026-deepmind-alphaproof-code.html.md)
- [Lean verification of the Riemann Hypothesis](https://silentzero.ooo/wiki/sources/2026-lean-fro-riemann-hypothesis.html.md)
- [LLMs are making formal software verification feasible at a much larger scale](https://silentzero.ooo/wiki/sources/2026-anthropic-llms-formal-verification.html.md)
- [seL4 Foundation: the news page, January to October 2026](https://silentzero.ooo/wiki/sources/2026-sel4-sel4-16-0.html.md)
- [Three bugs in Anthropic's verified Rattle parser](https://silentzero.ooo/wiki/sources/2026-valauskas-bugs-verified-parser.html.md)
- [three specification bugs in seL4](https://silentzero.ooo/wiki/sources/2026-horowitz-three-specification-bugs.html.md)

## Related pages

- [Drivers](https://silentzero.ooo/wiki/design/drivers.html.md)
- [Real-time loops](https://silentzero.ooo/wiki/design/real-time-loops.html.md)
- [The broker](https://silentzero.ooo/wiki/design/broker.html.md)
- [The kernel](https://silentzero.ooo/wiki/design/kernel.html.md)
- [The safety path](https://silentzero.ooo/wiki/design/safety-path.html.md)
- [Functional correctness](https://silentzero.ooo/wiki/concepts/functional-correctness.html.md)
- [Memory-safe code](https://silentzero.ooo/wiki/concepts/memory-safe-code.html.md)
- [Proof automation](https://silentzero.ooo/wiki/concepts/proof-automation.html.md)
- [AnTT](https://silentzero.ooo/wiki/systems/antt.html.md)
- [Lean](https://silentzero.ooo/wiki/systems/lean.html.md)
- [Rattle's x86 model](https://silentzero.ooo/wiki/systems/rattle-x86-model.html.md)
- [Verus](https://silentzero.ooo/wiki/systems/verus.html.md)
