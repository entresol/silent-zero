# CompCert4Lean

> CompCert’s verified core ported from Rocq to Lean in about six weeks by one expert directing agents; 4,908 obligations closed, 1,091 erased statements caught by audit. measurement, read in part.

Source · Wang, Chen, Long and Rinard 2026 · LLM reviewed · updated 2026-12-07 · https://silentzero.ooo/wiki/sources/2026-wang-compcert4lean-porting-verified.html

Cong Wang (Tsinghua University), Zhiyang Chen and Fan Long (University of Toronto) and Martin Rinard (MIT), "CompCert4Lean: Porting a Verified C Compiler to Lean in Six Weeks with Parallel Coding Agents", arXiv 2611.21084v1 [cs.PL], 16 November 2026. A preprint. [arXiv](https://arxiv.org/abs/2611.21084). Read in part: the abstract, §1, §2, the start of §3, the cost accounting (Tables 2, 3), the evaluation's test limits and the conclusion; §3.2 to §3.6, §5 and the appendices were skimmed.

## What it shows

- **The result (abstract, §1).** CompCert 3.17's verified core, from the typed CompCert C syntax tree to x86-64 assembly, is ported from Rocq to Lean. One expert directed parallel LLM agents; the port took about six weeks. It closes all 4,908 recorded proof obligations without project-specific axioms; an audit of 75,348 declarations finds only Lean's three standard axioms. The scope is 149,038 lines of Rocq in 154 modules (§1).
- **The workflow (§2.2, §3).** The development is cut along its dependency graph into 166 units (154 source components and 12 shared providers). Agents first translate definitions and theorem statements; independent reviewers audit them against the Rocq source before proofs are rebuilt. The first audit found 1,091 theorem statements that had been reduced to `True` and that the build had accepted.
- **Human part (§4.1).** Of 1,071 human interactions, 88.8 per cent concerned workflow and coordination; three supplied technical direction.
- **Cost (Table 2).** The recorded usage is 83.53 billion tokens over 12,435 sessions, with partial coverage of provider billing.
- **Fidelity (§2.1, §5.2).** The port passes 139 applicable CompCert small tests at two optimisation levels. Differential tests find byte-identical code after each of the nine RTL stages for 18,807 programs at O2 and 18,808 at O0, and identical results on 37.4 million inputs to specification functions; the output-level tests also record 37 discrepancies, two from undefined behaviour and 35 from mixing the two compilers' calling conventions (§5.2, Table 6).
- **Improving the compiler (§5.3).** With 24 active hours per environment, one model, called GPT-6-astra in the paper, produced a Lean candidate with 11.7 per cent lower runtime of the generated programs on 29 small tests, against 2.3 per cent for a Rocq candidate, both relative to the original CompCert 3.17; on ten SPEC inputs 6.9 against 2.2 per cent. The end-to-end theorem is kept in both. The Lean runs completed 106 full builds with proofs, the Rocq runs 40, under broadly comparable token use (§1). The paper ran three models, one campaign each per environment (§5.3, Table 7): on SPEC one of them did slightly worse in Lean than in Rocq, the Lean candidates cost more compile time (for GPT-6-astra a ratio of 2.05 against 1.05), and its Lean candidate added three verified passes and changed 2,833 source lines against 252 in Rocq. The authors call the gains observations, not established improvements on unseen workloads.

## How

A development report of one project. Correctness is the backward simulation from the source semantics to the assembly semantics for every successful compilation (§2.1). The trusted base is that of CompCert with changes: the Lean kernel replaces the Rocq kernel, the Lean compiler and runtime replace extraction and the OCaml toolchain, and an unverified serialisation bridge to the reused OCaml front end is added (§2.1). The C compiler that compiles the Lean output is also in the trusted base (§2.1). The register allocator stays untrusted and is checked by a verified validator (§2.1).

## Limits

What the authors say themselves:

- A Lean proof can check an incorrectly translated statement; checked proofs do not show the statement preserves the intended meaning (§1). Correspondence with the Rocq development rests on audits and tests, not on a mechanised equivalence theorem (§1).
- The tests do not execute the Lean semantics as a whole and say nothing about the proofs; the parser, the printer and the assembler are shared code; the passes from register allocation on are checked only on outputs; and the corpus rarely exercises jump tables, variadic functions, function pointers, `setjmp` and some kinds of inlining (Appendix E, limitations).
- The floating-point operations were redefined with Lean's own model and no theorem relates the two; the tests are the only evidence (Appendix E).
- One optimisation campaign per environment cannot separate the effects of the model, the proof automation, the repository's structure and the search choices (§1). The runtime gains include differences already present in the starting compilers; the SPEC runs are not reportable scores (§1).

A careful reader adds the following (inference). Everything here is the authors' own and unreplicated. The 1,091 erased statements show the point the wiki already records for [Proof automation](https://silentzero.ooo/wiki/concepts/proof-automation.html.md): the check of a proof is only as good as the check of its statement.

## Against the wiki

- [Proof automation](https://silentzero.ooo/wiki/concepts/proof-automation.html.md): **extends**. Another compiler case with agents, here a migration of existing proofs, where the earlier cases write new proofs or check certificates.
- [the Axon compiler](https://silentzero.ooo/wiki/sources/2026-rinard-testing-credible-compilation.html.md): **extends**. The same author's Axon compiler is a new development whose optimisations are checked by a certificate checker; this port keeps a full proof, with a validator for register allocation (our reading: the source may name further validated services).
- [Translation validation](https://silentzero.ooo/wiki/concepts/translation-validation.html.md): **confirms** that a verified compiler can mix proof and validation: CompCert's register allocator is checked by a verified validator (§2.1).

## For Silent Zero

Context only. No `design/` page changes. [The kernel](https://silentzero.ooo/wiki/design/kernel.html.md) rests on proofs about C code and on a verified compiler or translation validation for the binary; this source says nothing about seL4's toolchain, and it does not make any of its proofs cheaper.

## Related pages

- [The kernel](https://silentzero.ooo/wiki/design/kernel.html.md)
- [Proof automation](https://silentzero.ooo/wiki/concepts/proof-automation.html.md)
- [Translation validation](https://silentzero.ooo/wiki/concepts/translation-validation.html.md)
- [Lean](https://silentzero.ooo/wiki/systems/lean.html.md)
- [Rocq](https://silentzero.ooo/wiki/systems/rocq.html.md)
- [Lean (undated): Validating a Lean Proof](https://silentzero.ooo/wiki/sources/nd-lean-validating-proofs.html.md)
- [the Axon compiler](https://silentzero.ooo/wiki/sources/2026-rinard-testing-credible-compilation.html.md)
