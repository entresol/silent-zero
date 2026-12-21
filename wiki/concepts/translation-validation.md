---
type: concept
status: reviewed
sources: [nd-trustworthy-wcet-worst-case, 2026-rinard-testing-credible-compilation, 2026-rinard-quantitative-comparison-credible, 2026-liao-llvm-translation-validation, 2026-wang-compcert4lean-porting-verified, 2026-zheng-assuring-learning-enabled, 2026-anthropic-rattle]
short: check each result, not the program that made it
updated: 2026-12-20
---

# Translation validation

Instead of proving a translator correct once, check each run of it: the translator produces its output, a small checker decides whether that output preserves the input's meaning, and a failed check discards the result. Trust then rests on the checker and on the statement it checks, not on the translator. Rinard's papers call the compiler form credible compilation and name it as the same thing ([[2026-rinard-quantitative-comparison-credible]], §1).

## State, December 2026

- **For seL4.** The proofs of the seL4 kernel cover its C code. For the worst-case timing analysis, translation validation links the binary to the C code, so that loop bounds proved on the C code carry over to the binary ([[nd-trustworthy-wcet-worst-case]]; see [[wcet-analysis]]). Whether that link covers the build analysed in the 2026 re-analysis is left open there ([[2026-sillitoe-resurrecting-sel4-wcet]]).
- **For compilers built by agents.** In the Axon compiler a coding agent wrote optimisations that a verified certificate checker accepts or rejects ([[2026-rinard-testing-credible-compilation]]). A comparison of both ways on three optimisations found the verified versions took roughly an order of magnitude more agent effort ([[2026-rinard-quantitative-comparison-credible]], §4.1; the author's own experiment).
- **With a model building the proof.** Trivet has a model write Lean proofs for LLVM transformations, and Lean's kernel accepts only what checks ([[2026-liao-llvm-translation-validation]]).
- **Mixed with proof.** In CompCert, and in its Lean port, the register allocator is not trusted and a verified validator checks its output ([[2026-wang-compcert4lean-porting-verified]], §2.1).
- **Inside a proved compiler.** Rattle's O3 backend proves as a whole that its code does what the function's intermediate code does. Inside it, the plan for where large locals live is checked, with a fallback to a plan that shares nothing, and an optional step that fails its check of selection, allocation or emission is dropped; its related-work list names Rideau and Leroy's validation of register allocation as the source of the allocation check ([[2026-anthropic-rattle]], O3 README, `RELATED_WORK.md`). Our reading: checks used as a fallback within a proof, not instead of one.
- **As a general split.** A 2026 research agenda names translation validation as a precedent for letting a model propose and a small checker accept ([[2026-zheng-assuring-learning-enabled]]; a position, not a measurement; see [[proof-automation]]).

Our reading: the pattern is the compiler-sized form of the project's own stance, an untrusted producer behind a small trusted check, but it carries over only where the output can be checked against a statement someone has verified to be the right one.

## Open questions

- Which of the checkers named here are themselves proved, and which are tested only; the sources differ.
