# AnTT

> Anthropic’s proof assistant in cubical type theory, written for and largely by agents: two kernels days old, an unpublished consistency proof, 591 known wrong yeses since August; Mathlib and a GRH proof translated.

System · LLM reviewed · updated 2026-12-20 · 3 sources · https://silentzero.ooo/wiki/systems/antt.html

A proof assistant for predicative Cartesian cubical type theory, written in Rust by Anthropic and published with [Rattle](https://silentzero.ooo/wiki/systems/rattle.html.md) (committed on 17 December 2026, public by 18 December), in which Rattle's contracts and proofs are written. Its README says it is "designed for large-scale verification projects consisting primarily of agent-authored code", and the overview says it was written "with agents as its users". Like Rattle it is a research preview, "Not maintained and not accepting contributions" ([Anthropic 2026e: Rattle (repository, research preview)](https://silentzero.ooo/wiki/sources/2026-anthropic-rattle.html.md), `antt/README.md`, `antt/docs/overview.md`).

## Licence and code

Apache License 2.0, "Copyright 2026 Anthropic PBC", in the folder `antt/` of [github.com/anthropics/rattle](https://github.com/anthropics/rattle); ported files keep their own notices. It is packaged as a Rust library that a host can embed. The authors have "only extensively tested AnTT on x86-64 Linux"; verdicts are vouched for there only, with overflow checks on (`antt/README.md`; overview).

## What it is

The README names Cubical Agda and cooltt as its closest models, and the theory follows published work on Cartesian cubical type theory (Angiuli et al., MSCS 2021) with higher inductive types (Cavallo and Harper). It has indexed and higher inductive types, univalence that computes, and classical axioms (excluded middle, choice) that a project can opt into. Tactics are terms, with no mutable goal state. A small kernel rechecks every term that the elaborator and the tactics write. `Prop`, the K rule, cumulativity, tactic scripts, macros and reflection are absent by design (overview, "What AnTT has").

## What a verdict rests on

- **Two kernels.** The main one gives the verdicts of `antt check`: 17,238 lines of code plus 8,233 of code that hands it terms (counted on 16 December 2026). A slower second kernel rechecks finished files in `antt-core`. For that second kernel, "a theorem in Lean, which is not published" says that it accepts no proof of false resting on no axiom. The theorem covers its own rules, which differ from AnTT's in places, gives no model under any axiom, says nothing about the main kernel, and "Neither the proof nor our patches of the translators are published, so you have our word for it." The rules were translated from Rust to Lean with Charon and Aeneas (overview).
- **The elaborator,** 410,123 lines, is trusted to turn text into the intended statement; "no second program checks that" (overview).
- **The cache,** on by default, is "its weakest part". "For a verdict of record, use an empty cache folder of its own … or `--no-cache`" (overview).
- **Consistency of the whole** is not proved: "decidability and canonicity of the rules for V and composite types, η at an empty type, and the combination of the parts lie outside every published theorem, so none says that the whole is consistent." That excluded middle and choice are consistent with the rules "is expected, not proved" (overview, "Against").

## Age and record

The overview states the age plainly. "AnTT is three months old, both kernels and the elaborator's core are days old", "it was written and attacked by one family of models, and no outside person has audited it." The main kernel "has days of attack behind it, not months, and may have holes. It was written in December." No person has read it line by line.

Its soundness record counts 591 "wrong yeses" on the trunk since 31 August 2026, "a lower bound", nearly all found by its own attacks on made-up text. Of these, 31 were cases where "a false statement was checked", 21 of them through the cache; 8 are still open; the main kernel had four closed proofs of false after it landed. AI agents attacked it daily from 3 September to 15 October, in the era of the old kernel, and on risky changes since. The team keeps unpublished lists of "some 750 open faults" (overview, "How it has been attacked").

In the Hacker News thread a commenter worried that a proof assistant should not be written by models. A developer answered that agent red-teaming had found many Lean kernel bugs, AnTT's kernel was kept small and close to the theory, and the proved second kernel's proof is unreleased (["Anthropic's Rattle Language"](https://silentzero.ooo/wiki/sources/2026-hn-anthropic-rattle-language.html.md)).

The overview sets AnTT beside Lean, Agda and Verus and says all have had soundness bugs, many found in 2026 by hunts with AI models. Its table gives Lean 25 other checkers, "two with proofs", and AnTT one, its second kernel. "The counts are no ranking."

## Demos

- **Mathlib.** "Nearly all of Lean's Mathlib" as an AnTT library, "including all but 88 of the 230,940 theorems outside of its tactics and deprecated names" (`antt/mathlib/README.md`). AnTT checks it cold "in about six minutes on 16 cores (preliminary)" (`antt/README.md`). The translated statements are not proved to mean what Lean's mean.
- **The Generalized Riemann Hypothesis.** A translation of an existing Lean proof for Dirichlet L-functions (repository `lsernau/grh-lean`, commit `72fead10`, not in the wiki's pool), 1.4 GB of proof terms, checked in about 10 minutes with 26 GiB on 16 cores, after about an hour to build the Lean proof; the team tested this on copies of Lean's compiled files and has not run the download commands against the public sites. The demo's README says "None of this is new mathematics" and quotes the credit of the proof's repository: "The proof is Levent Alpöge's, with Claude." The top README adds "this proof has not been peer-reviewed yet". The check rests on two axioms, excluded middle and a choice function of the team's own, whose consistency with AnTT "no published result shows" (`antt/mathlib/README.md`; README, "Demos").

Context, from another source: on 21 November 2026 the Lean FRO and the Mathlib Initiative certified Alpöge's 17-million-line Lean proof of the Riemann Hypothesis, checked by Lean's kernel and independent checkers, two of them with formal soundness proofs ([Lean verification of the Riemann Hypothesis](https://silentzero.ooo/wiki/sources/2026-lean-fro-riemann-hypothesis.html.md)). That statement names no repository, and neither source says how Alpöge's library relates to `lsernau/grh-lean`; the statement does not mention AnTT. Our reading: the AnTT demo adds one more checker in a different type theory, for a translated proof, and shows AnTT's scale; it is not new evidence about the mathematics, as its README says itself.

## For Silent Zero

Our reading: AnTT matters to Silent Zero only through Rattle. A proof checker days old, with known open faults and unpublished consistency proofs, would put anything proved with it under *assumed* in the paper's terms. seL4's proofs, by contrast, are checked in [Isabelle/HOL](https://silentzero.ooo/wiki/systems/isabelle.html.md) ([seL4](https://silentzero.ooo/wiki/systems/sel4.html.md)). AnTT's README suggests bootstrapping, writing its fast kernel in Rattle; that is AnTT's proof kernel, not an operating-system kernel.

## Open questions

- Whether the proof of the second kernel and the agents' consistency proofs in Agda and Lean will be published.
- Whether an outside checker accepts AnTT's terms; the overview describes an export for outside checkers.

## Sources

- ["Anthropic's Rattle Language"](https://silentzero.ooo/wiki/sources/2026-hn-anthropic-rattle-language.html.md)
- [Anthropic 2026e: Rattle (repository, research preview)](https://silentzero.ooo/wiki/sources/2026-anthropic-rattle.html.md)
- [Lean verification of the Riemann Hypothesis](https://silentzero.ooo/wiki/sources/2026-lean-fro-riemann-hypothesis.html.md)

## Related pages

- [The kernel](https://silentzero.ooo/wiki/design/kernel.html.md)
- [Proof automation](https://silentzero.ooo/wiki/concepts/proof-automation.html.md)
- [Isabelle](https://silentzero.ooo/wiki/systems/isabelle.html.md)
- [Lean](https://silentzero.ooo/wiki/systems/lean.html.md)
- [Rattle](https://silentzero.ooo/wiki/systems/rattle.html.md)
- [Rattle's x86 model](https://silentzero.ooo/wiki/systems/rattle-x86-model.html.md)
- [seL4](https://silentzero.ooo/wiki/systems/sel4.html.md)
- [Verus](https://silentzero.ooo/wiki/systems/verus.html.md)
