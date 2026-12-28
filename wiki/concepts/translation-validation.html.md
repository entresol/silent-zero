# Translation validation

> Checking each result of a translator instead of proving it: loop bounds carried to the seL4 binary, credible compilation, Trivet, CompCert’s validated register allocator, checks inside Rattle’s proved backend.

Concept · LLM reviewed · updated 2026-12-20 · 7 sources · https://silentzero.ooo/wiki/concepts/translation-validation.html

Instead of proving a translator correct once, check each run of it: the translator produces its output, a small checker decides whether that output preserves the input's meaning, and a failed check discards the result. Trust then rests on the checker and on the statement it checks, not on the translator. Rinard's papers call the compiler form credible compilation and name it as the same thing ([credible compilation against verification](https://silentzero.ooo/wiki/sources/2026-rinard-quantitative-comparison-credible.html.md), §1).

## State, December 2026

- **For seL4.** The proofs of the seL4 kernel cover its C code. For the worst-case timing analysis, translation validation links the binary to the C code, so that loop bounds proved on the C code carry over to the binary ([WCET analysis of seL4](https://silentzero.ooo/wiki/sources/nd-trustworthy-wcet-worst-case.html.md); see [WCET analysis](https://silentzero.ooo/wiki/concepts/wcet-analysis.html.md)). Whether that link covers the build analysed in the 2026 re-analysis is left open there ([Resurrecting seL4's WCET Analysis](https://silentzero.ooo/wiki/sources/2026-sillitoe-resurrecting-sel4-wcet.html.md)).
- **For compilers built by agents.** In the Axon compiler a coding agent wrote optimisations that a verified certificate checker accepts or rejects ([the Axon compiler](https://silentzero.ooo/wiki/sources/2026-rinard-testing-credible-compilation.html.md)). A comparison of both ways on three optimisations found the verified versions took roughly an order of magnitude more agent effort ([credible compilation against verification](https://silentzero.ooo/wiki/sources/2026-rinard-quantitative-comparison-credible.html.md), §4.1; the author's own experiment).
- **With a model building the proof.** Trivet has a model write Lean proofs for LLVM transformations, and Lean's kernel accepts only what checks ([Trivet](https://silentzero.ooo/wiki/sources/2026-liao-llvm-translation-validation.html.md)).
- **Mixed with proof.** In CompCert, and in its Lean port, the register allocator is not trusted and a verified validator checks its output ([CompCert4Lean](https://silentzero.ooo/wiki/sources/2026-wang-compcert4lean-porting-verified.html.md), §2.1).
- **Inside a proved compiler.** Rattle's O3 backend proves as a whole that its code does what the function's intermediate code does. Inside it, the plan for where large locals live is checked, with a fallback to a plan that shares nothing, and an optional step that fails its check of selection, allocation or emission is dropped; its related-work list names Rideau and Leroy's validation of register allocation as the source of the allocation check ([Anthropic 2026e: Rattle (repository, research preview)](https://silentzero.ooo/wiki/sources/2026-anthropic-rattle.html.md), O3 README, `RELATED_WORK.md`). Our reading: checks used as a fallback within a proof, not instead of one.
- **As a general split.** A 2026 research agenda names translation validation as a precedent for letting a model propose and a small checker accept ([a neuro-symbolic assurance agenda for learning-enabled CPS](https://silentzero.ooo/wiki/sources/2026-zheng-assuring-learning-enabled.html.md); a position, not a measurement; see [Proof automation](https://silentzero.ooo/wiki/concepts/proof-automation.html.md)).

Our reading: the pattern is the compiler-sized form of the project's own stance, an untrusted producer behind a small trusted check, but it carries over only where the output can be checked against a statement someone has verified to be the right one.

## Open questions

- Which of the checkers named here are themselves proved, and which are tested only; the sources differ.

## Sources

- [a neuro-symbolic assurance agenda for learning-enabled CPS](https://silentzero.ooo/wiki/sources/2026-zheng-assuring-learning-enabled.html.md)
- [Anthropic 2026e: Rattle (repository, research preview)](https://silentzero.ooo/wiki/sources/2026-anthropic-rattle.html.md)
- [CompCert4Lean](https://silentzero.ooo/wiki/sources/2026-wang-compcert4lean-porting-verified.html.md)
- [credible compilation against verification](https://silentzero.ooo/wiki/sources/2026-rinard-quantitative-comparison-credible.html.md)
- [the Axon compiler](https://silentzero.ooo/wiki/sources/2026-rinard-testing-credible-compilation.html.md)
- [Trivet](https://silentzero.ooo/wiki/sources/2026-liao-llvm-translation-validation.html.md)
- [WCET analysis of seL4](https://silentzero.ooo/wiki/sources/nd-trustworthy-wcet-worst-case.html.md)

## Related pages

- [Proof automation](https://silentzero.ooo/wiki/concepts/proof-automation.html.md)
- [WCET analysis](https://silentzero.ooo/wiki/concepts/wcet-analysis.html.md)
- [Lean](https://silentzero.ooo/wiki/systems/lean.html.md)
- [access control as verified parse constraints](https://silentzero.ooo/wiki/sources/2026-iammongkol-access-control-verified.html.md)
- [binary verification of seL4 on RISC-V](https://silentzero.ooo/wiki/sources/2021-hensoldt-extended-trustworthiness-binary.html.md)
- [Resurrecting seL4's WCET Analysis](https://silentzero.ooo/wiki/sources/2026-sillitoe-resurrecting-sel4-wcet.html.md)
