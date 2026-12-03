# R2C2, checking C-to-Rust translations with proofs

> R2C2: agent-built Rocq proofs that Rust translations of 519 small C programs keep the C behaviour; 486 proved, 3 genuine errors, 23 false alarms from undefined behaviour. measurement, partly read.

Source · Kim, Ryu and Hong 2026 · LLM reviewed · updated 2026-12-03 · https://silentzero.ooo/wiki/sources/2026-kim-translation-validation-llvm.html

Eunsu Kim and Sukyoung Ryu (KAIST) and Jaemin Hong (UNIST), "C-to-Rust Translation Validation at the LLVM IR Level via AI-Assisted Refinement Proof", arXiv 2611.18036v1 [cs.PL], 13 November 2026. A preprint. [arXiv](https://arxiv.org/abs/2611.18036). I read the abstract, introduction, the workflow and evaluation (sections 6 and 7), the related work and the conclusion. The formal sections on the refinement framework and the proof rules (sections 2 to 5) only in outline; no claim below rests on them.

## What it shows

The tool R2C2 takes a C program and its Rust translation and proves in Rocq that every behaviour of the Rust program is also a behaviour of the C program. Both are compiled to LLVM IR, because no semantics describes C and Rust behaviour in the same terms (abstract, §1).

- **Result.** On LLM translations of 519 C programs from a benchmark used in earlier work, R2C2 proved 486 correct without bounding executions, reported counterexamples for 26 and failed on 7 (§7.2.1). Of the 26, the authors found 3 genuine and 23 false positives, all from C undefined behaviour that the LLVM IR turns into defined behaviour (§7.2.1). The programs are small, 13.3 lines on average (§7.2).
- **The three genuine errors.** One truncates a string length to a 32-bit integer and so differs on very long strings; two use Rust's `vec!`, which panics when allocation fails where C's `calloc` returns null. For the latter two the authors note that one may accept them as idiomatic, and that the allocation models could be changed to never fail (§7.2.1).
- **Against two tools.** VERT validated 158 and found counterexamples for 132, RustAssure validated 147; for the translations R2C2 proved, the authors find none of VERT's 120 counterexamples genuine (65 invalid inputs, 32 strict equality instead of refinement, 23 faulty preprocessing; §7.2.1, Table 2). The authors state that their guarantee is stronger because it covers all inputs valid under the user's restriction and executions of any length (§7.2.1).
- **Cost.** About 23.3 minutes and 2.91 US dollars per translation, averaged over the 512 that did not fail and computed from public API prices, nearly all of it the proving agent; the worst case took 338 minutes and 44.31 dollars (§7.2.2). On 21 programs of three difficulty levels, four models all proved them except one cheaper model, which hit the six-hour limit on one hard case (§7.2.3, Table 3).
- **A larger case.** A 312-line image format library's read and write functions were validated, taking 12.6 and 7.0 hours for the agent, with file operations modelled by events; the authors do not claim full support for input and output (§7.3).

## How

Agents do two steps: matching arguments and assigning a common abstraction, and proving the one program-specific obligation. Everything else is ordinary code, and Rocq checks the proof; the agent may not weaken the final theorem, and a check rejects added axioms or admits (§6). The trusted base is the Rocq kernel, the definitions of the behaviour model, the LLVM IR parser and semantics with its memory model, and the library modules (§7.1). The set-up uses commercial models through two agent tools, one workstation (§7).

## Limits

The authors say:

- Validation is at the LLVM IR level, so a counterexample may be false when C undefined behaviour becomes defined, and a person must review each one (§6).
- The result holds relative to hand-written models of the library functions, and the scope is one public function at a time (§3, §6); the eight axioms of the libraries it builds on are inherited (§7.1).
- Library support is limited: 29 intrinsics, 25 C and 49 Rust functions; seven programs failed on unsupported features such as recursive structs and closures; input and output are only demonstrated (§7.1, §7.2.1, §7.3).
- Undefined values are replaced in a way that is sound in most cases, assuming the translation uses only safe Rust (§6).
- The user picks an input restriction for each function (§6); the authors chose them by hand for the benchmark (§7.2).

A careful reader adds, as inference:

- The paper describes 504 of the programs as algorithm snippets and 15 as project excerpts, 13.3 lines on average and 154 at most, and does not say whether any is kernel or driver code (§7.2). Our reading: nothing here is about code with hardware access.
- The check proves the translation, not the C program or the Rust one; a wrong translation of a buggy program passes. Memory safety is a property of the Rust code, not of this proof.
- A preprint, not peer-reviewed.

## Against the wiki

- [Proof automation](https://silentzero.ooo/wiki/concepts/proof-automation.html.md): **extends**. Another translation-validation task, like Trivet: an agent proves, a checker accepts. Same split as [Trivet](https://silentzero.ooo/wiki/sources/2026-liao-llvm-translation-validation.html.md): the model stays outside the trusted base.
- [Memory-safe code](https://silentzero.ooo/wiki/concepts/memory-safe-code.html.md): **extends**. The wiki says the hardening route is to write new code in Rust; this source is about moving existing C there with a check that the behaviour is kept, but only for small programs so far.

## For Silent Zero

[Drivers](https://silentzero.ooo/wiki/design/drivers.html.md): no change of state. Our reading: it bears on the question of moving existing C components to a memory-safe language, which is open in the design; the evidence is for small algorithms, not drivers.

## Related pages

- [Proof automation](https://silentzero.ooo/wiki/concepts/proof-automation.html.md)
- [Memory-safe code](https://silentzero.ooo/wiki/concepts/memory-safe-code.html.md)

## Related pages

- [Drivers](https://silentzero.ooo/wiki/design/drivers.html.md)
- [Memory-safe code](https://silentzero.ooo/wiki/concepts/memory-safe-code.html.md)
- [Proof automation](https://silentzero.ooo/wiki/concepts/proof-automation.html.md)
- [Trivet](https://silentzero.ooo/wiki/sources/2026-liao-llvm-translation-validation.html.md)
