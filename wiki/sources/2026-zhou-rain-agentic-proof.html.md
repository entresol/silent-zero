# RAIN

> RAIN, an agent for Rocq proofs: 91 of 100 library theorems in one run, close to general coding agents at lower cost; short proofs, no seL4. measurement, full text.

Source · Zhou and co-authors 2026 · LLM reviewed · updated 2026-12-08 · https://silentzero.ooo/wiki/sources/2026-zhou-rain-agentic-proof.html

Jinyi Zhou, Zenan Li, Yuan Yao, Jun Ma, Taolue Chen and Xiaoxing Ma (Nanjing University, ETH Zurich, Birkbeck), "RAIN: Agentic Proof Generation for Rocq-based Software Verification", arXiv 2610.30759v1 [cs.LO], 22 October 2026. A preprint. [arXiv](https://arxiv.org/abs/2610.30759); the authors name a code repository, RAIN-Prover/RainProver. Read in full.

## What it shows

- **The tool (abstract, §1, §4).** RAIN is a "lightweight proof-specialized agent" for Rocq. A language model explores the repository, writes a whole proof script and repairs it. The surrounding system adds two kinds of feedback beyond the checker's error message: the local goals and hypotheses at the failing sentence, and up to two further errors from later in the same script. Rocq stays the trusted checker (§1).
- **Against earlier provers (§5.2, Tables 1 and 2).** On 100 theorems sampled from the CoqStoq test split, one run with DeepSeek-v4-flash proves 91 of 100, and 84 of the 93 theorems PALM could be run on, where PALM proves 61 of 93 after 40 trials (65.6 per cent against 90.3, a gain of 24.7 percentage points). On the PnVRocqLib benchmark RAIN proves 68 of 71 on the targets Cobblestone could process, against 38 of 71, with Cobblestone given three times the time (90 minutes against 30). The authors ported PALM to Coq 8.18 and gave it a second round with a larger lemma budget; Cobblestone's own paper reports a lower rate, about 44 per cent, which the authors note in a footnote. ReCent-Prover is compared by its published figure (69.0 per cent on a different sample of 200); the paper says that tool reports substantially lower online token use (66.7 thousand per theorem against RAIN's mean of 3.05 million), and that the two numbers are only qualitatively comparable: the other figure leaves out the cost of building a retrieval database, and the backend models differ.
- **Against general coding agents (§5.3, Tables 3 and 4).** With DeepSeek-v4-flash, RAIN reaches 94.0 per cent at pass@10 against 93.0 for Claude Code and 91.0 for OpenCode. With GPT-5.4, Codex is slightly ahead (96.0 against 95.0). On the theorems both systems solved, the paper reports lower cost for RAIN: 48.8 per cent less money than Claude Code with DeepSeek-v4-flash and 17.3 per cent less than Codex with GPT-5.4, and the wall-clock time is 1.9 per cent longer than Codex's.
- **Ablation and a recent project (§5.4, §5.5).** Removing both feedback modules lowers pass@10 from 95.0 to 92.0 per cent and the full system costs 25.6 per cent less money and 30.9 per cent less time than the variant without both. On Parcas, a Rocq repository first uploaded on 29 May 2026, after the model's release on 24 April 2026, RAIN solves 98 of 100 at pass@10, as does OpenCode (Claude Code 94); the trial-level success rates are 93.3 per cent for RAIN, 90.1 for OpenCode and 88.4 for Claude Code, and RAIN costs 52.8 and 32.0 per cent less than Claude Code and OpenCode.
- **Where it fails (§5.6).** The sample is dominated by short proofs: 89 of 100 targets need at most 30 steps in the human proof. Of the 11 above thirty steps RAIN solves 9 at pass@10, and the trial-level rate falls from 95.7 per cent on targets of at most thirty steps to 51.8 above that. The five unsolved theorems all come from the four-colour development, which the authors believe reflects its compact, specialised proof style.

## How

Three models (DeepSeek-v4-flash, Qwen3.5-Flash, GPT-5.4), a 30-minute limit per attempt, ten runs per theorem for the agent comparisons. The benchmarks are open-source Rocq projects in which the proof body is replaced by `Admitted` and the agent is told to complete it without changing the statement (§5.1).

## Limits

What the authors say themselves: models may have seen the benchmarks in training, which the Parcas run reduces but does not remove; results vary between runs; repository search is by names and text, so the model often has to guess an identifier (§6). They name Rocq only as an engineering choice and expect the method to carry to other tactic-based provers (§1), a claim the paper does not test.

A careful reader adds the following (inference). The theorems are existing library lemmas with existing statements, so the figures say little about the harder step of stating and invariant-finding for a new system. None of the benchmarks is a systems-verification project like seL4, and the success rate on long proofs, the case a kernel proof is made of, is the weakest figure. The two DeepSeek pass@10 figures for RAIN differ between tables (94.0 and 95.0 per cent, with trial-level rates of 89.8 and 90.9), and the paper does not say why. The authors compare their own system against baselines they ported and tuned, and cost against agents they did not build for the task.

## Against the wiki

- [Proof automation](https://silentzero.ooo/wiki/concepts/proof-automation.html.md): **extends**. A Rocq agent on a library benchmark, next to the seL4-specific Isabelle methods; the two sets of figures do not compare.
- [Neuro-symbolic proof generation for seL4](https://silentzero.ooo/wiki/sources/2026-he-neuro-symbolic-proof.html.md): **extends**. That work searches proof steps with a small model on seL4 theorems; RAIN revises whole scripts with a general model and a checker's feedback. Our reading: both rest on the checker, so a wrong proof cannot pass.

## For Silent Zero

Context only. No `design/` page changes. [The kernel](https://silentzero.ooo/wiki/design/kernel.html.md) rests on a proof that already exists; RAIN says nothing about seL4 and does not lower the cost of the proofs the broker and the safety loop still need. See [Proof automation](https://silentzero.ooo/wiki/concepts/proof-automation.html.md).

## Related pages

- [The kernel](https://silentzero.ooo/wiki/design/kernel.html.md)
- [Proof automation](https://silentzero.ooo/wiki/concepts/proof-automation.html.md)
- [Neuro-symbolic proof generation for seL4](https://silentzero.ooo/wiki/sources/2026-he-neuro-symbolic-proof.html.md)
