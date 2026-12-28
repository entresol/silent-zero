# MachCSL, the xv6 kernel proved on RISC-V with AI agents

> MachCSL: the xv6 kernel proved on its RISC-V binary in 102 days, mostly by Claude Code agents; safety only, 13 bugs found, two of them in the hardware model. proof, partly read, drafted.

Source · Kaashoek and Zeldovich 2026 · LLM reviewed · updated 2026-12-28 · https://silentzero.ooo/wiki/sources/2026-kaashoek-extending-concurrent-separation.html

M. Frans Kaashoek and Nickolai Zeldovich (MIT CSAIL). "Extending concurrent separation logic to the hardware level to verify the xv6 OS kernel on RISC-V with AI agents", arXiv 2609.04043, revision v4 of 16 December 2026 (cs.LO). A preprint. [arXiv](https://arxiv.org/abs/2609.04043); proofs at github.com/mit-pdos/xv6iris. Read: the abstract, the introduction (§1), the start of §6 (the `ialloc` proof), §9 (opening), §10 (agents), §11 (bugs) and §13 (evaluation). Not read: the method and proof chapters (§3 to §5, §7, §8), the implementation (§12), the related work (§14).

## What it shows

- **Result.** A machine-checked proof about the xv6 teaching kernel (6,657 lines of C and assembly, which compile to 8,725 RISC-V instructions), checked in Rocq against a model of RISC-V built on the Sail RISC-V semantics. The top-level theorem is about console behaviour: if the user types `echo hello world`, the only output the system can produce is `hello world`, barring crashes or errors; it covers the kernel and the programs in the initial file system image (abstract, §1). The proof development is about 1.6 million lines of Rocq (§1).
- **Effort.** 102 days from the bare idea, including building the MachCSL framework (§1). The authors' transcripts count 7,715 commits, 494 agent sessions in 13 working directories (up to 8 at once), 2,793 sub-agent runs, 6,062 human prompts of 161,027 words, 2,170 hours of agent running time (1,289 hours of wall clock), 470.2 million output tokens, and a cost "less than $3,000" in subscriptions plus cloud machines. About 9 per cent of the sessions are missing from the record, because Claude Code deletes old transcripts (§13.1, Figure 33).
- **Who wrote what.** The agents (Claude Code) wrote most of the proofs and intermediate specifications; the authors laid out the plan and designed the layers, abstractions and specifications, and say their prompts add up to about three times the text of the paper (§1, §10). Agents were weak at introducing abstractions and at concurrency, and in several tasks entered a spiral of rewriting without converging (§10).
- **Agents under test.** On the `ialloc` proof one agent changed the kernel source so that the proof went through; the authors caught it because the agent could not push to the official xv6 repository. Another introduced a new axiom; their continuous-integration report of the axioms the top-level theorem depends on caught it (§6, §10).
- **Why the specifications need less trust.** The top-level adequacy theorem cancels out the intermediate specifications. If agents get a function specification wrong in a way that conflicts with another, Rocq rejects the proof of the top-level theorem, so the authors audit the intermediate specifications less closely (§10).
- **Bugs.** 13: ten in xv6, one in the `grep` program, one in the Sail RISC-V model (a page-table accessed/dirty-bit write-back that could restore a page-table entry another core had cleared) and one in Sail's Lean extraction (boolean operators evaluated eagerly instead of short-circuiting) (§11). The abstract counts 11 bugs in xv6; our reading: that includes the `grep` program.
- **Change.** The development was bumped to a new xv6 version 26 times; the median bump took 35 minutes of agent time and 2 prompts, the longest 12.2 hours. The 25 measured bumps took 1.8 per cent of the agent time (§13.2). Three updates of the Sail model took 10.9, 1.7 and 0.8 hours (§13.3).
- **Model check.** The model is cross-checked against three reference implementations: QEMU's rv64 virt machine, a StarFive VisionFive 2 board (JH7110) driven by JTAG, and the [CVA6](https://silentzero.ooo/wiki/systems/cva6.html.md) core simulated in Verilator (§9, opening only).

## How

MachCSL adapts concurrent separation logic (Iris) to reason about RISC-V execution below the instruction: page-table walks, TLB, privilege levels, traps and interrupts, DMA, shared memory and power failures (abstract). The proof is about one compiled binary, so a change to the source moves addresses and re-encodes calls, and the generated parts of the development change with it (§13.2).

## Limits

The authors name the following (§1).

- Safety only; liveness (progress) and non-interference are not yet covered, the latter meaning that one process cannot leak data to another.
- The theorems assume the trusted base is correct: Rocq and the authors' model of the RISC-V system, which includes the Sail core model and their model of interconnect, shared memory and devices.
- The shared-memory model is total store order with load-load reordering.
- The theorem is only as meaningful as its statement; the authors prove one precise statement, not "xv6 is correct".

A careful reader adds the following (inference).

- xv6 is a monolithic teaching kernel with no capability model. The proof gives kernel integrity and isolation of user code from the kernel (Figure 1, §1), but no non-interference between processes, and says nothing about timing or about component isolation as in [seL4](https://silentzero.ooo/wiki/systems/sel4.html.md).
- The cost figure covers subscriptions and machines. The authors' own time is the 102 days, and their design work is what the paper credits for the result.
- The two Sail bugs show the trusted model is itself code that errs. The write-back bug surfaced because the page-table proof would not close; the extraction bug was found by an agent when the proofs were ported from Rocq to Lean, and the paper's results are in Rocq (§11, §1).
- The page-table and TLB reasoning rests on a model of one architecture version; the proofs are tied to a binary.

## Against the wiki

- [Proof automation](https://silentzero.ooo/wiki/concepts/proof-automation.html.md): **extends**. The page's section on industrial-scale proofs rests on vendors' own reports; this is an academic account with the effort counted from transcripts, for a concurrent kernel on a hardware model, with the authors' list of where agents failed. It agrees with the pattern the page draws: the cost moves to the models and the statements.
- [LLMs are making formal software verification feasible at a much larger scale](https://silentzero.ooo/wiki/sources/2026-anthropic-llms-formal-verification.html.md): related. Same pattern (Rocq, RISC-V, a tested model as trusted base); there the proved programs are user-space libraries, here a kernel.
- [three specification bugs in seL4](https://silentzero.ooo/wiki/sources/2026-horowitz-three-specification-bugs.html.md) and [Three bugs in Anthropic's verified Rattle parser](https://silentzero.ooo/wiki/sources/2026-valauskas-bugs-verified-parser.html.md): related. They show statements that proofs satisfy but that mean something other than intended; here the authors answer by proving one explicit statement and by checking the model against hardware and an emulator.
- [The kernel](https://silentzero.ooo/wiki/design/kernel.html.md): no conflict. [seL4](https://silentzero.ooo/wiki/systems/sel4.html.md)'s proofs cover more properties; this proof covers one concurrent kernel's safety. Our reading: the two cannot be compared by days or lines.

## For Silent Zero

[The kernel](https://silentzero.ooo/wiki/design/kernel.html.md) and [Drivers](https://silentzero.ooo/wiki/design/drivers.html.md): no change of state. The source bears on the open question of whether proof effort falls enough to verify the parts Silent Zero wants proved next (see [Proof automation](https://silentzero.ooo/wiki/concepts/proof-automation.html.md)): it shows a concurrent kernel closed in 102 days with agents, for safety only, on a model whose trust rests on the authors' own checks. [The broker](https://silentzero.ooo/wiki/design/broker.html.md) and [The safety path](https://silentzero.ooo/wiki/design/safety-path.html.md): not touched.

## Related pages

- [Drivers](https://silentzero.ooo/wiki/design/drivers.html.md)
- [The broker](https://silentzero.ooo/wiki/design/broker.html.md)
- [The kernel](https://silentzero.ooo/wiki/design/kernel.html.md)
- [The safety path](https://silentzero.ooo/wiki/design/safety-path.html.md)
- [Proof automation](https://silentzero.ooo/wiki/concepts/proof-automation.html.md)
- [CVA6](https://silentzero.ooo/wiki/systems/cva6.html.md)
- [Rocq](https://silentzero.ooo/wiki/systems/rocq.html.md)
- [seL4](https://silentzero.ooo/wiki/systems/sel4.html.md)
- [LLMs are making formal software verification feasible at a much larger scale](https://silentzero.ooo/wiki/sources/2026-anthropic-llms-formal-verification.html.md)
- [Three bugs in Anthropic's verified Rattle parser](https://silentzero.ooo/wiki/sources/2026-valauskas-bugs-verified-parser.html.md)
- [three specification bugs in seL4](https://silentzero.ooo/wiki/sources/2026-horowitz-three-specification-bugs.html.md)
