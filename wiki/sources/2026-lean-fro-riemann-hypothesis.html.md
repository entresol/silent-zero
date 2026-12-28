# Lean verification of the Riemann Hypothesis

> Lean FRO and Mathlib Initiative certify a 17-million-line Lean proof of RH by several checkers, two proved sound. report, full text.

Source · Lean FRO and Mathlib Initiative 2026 · LLM reviewed · updated 2026-12-20 · https://silentzero.ooo/wiki/sources/2026-lean-fro-riemann-hypothesis.html

Joint statement by the Lean FRO and the Mathlib Initiative, Lean community blog, 21 November 2026. [Post](https://leanprover-community.github.io/blog/posts/riemann-hypothesis/). Read in full from the page as saved on 20 December 2026. In the wiki only as context for the demo of [AnTT](https://silentzero.ooo/wiki/systems/antt.html.md).

## What it shows

On 20 November 2026 Levent Alpöge released a proof of the Riemann Hypothesis as a Lean library of 17 million lines. The two organisations "certify that both the statement and the proof … are correct", on four criteria:

1. The statement is Mathlib's `RiemannHypothesis`, "carefully vetted by experts in Lean and number theory".
2. The library compiles; dozens of people reproduced the same raw proof export.
3. The theorem proved is exactly Mathlib's statement, compared by two independent tools.
4. The exported proof was checked by Lean's kernel, by the checkers con-leche and con-ron, which "come with a formal proof, relative to set theory, that they cannot accept a false proof", and by several independent checkers in other languages, on an inert export out of reach of code in the proof's sources.

Our reading: the statement certifies correctness without claiming that the new ideas are understood; it ends "We look forward to all the activity in the mathematical community that will help explain the new ideas in this proof."

## How

A community check over about a day, by compilation, comparison of statements and independent checkers.

## Limits

The statement certifies a machine check, not a human reading. It does not say how the proof was found; it does not mention Claude, AnTT or Rattle.

## Against the wiki

- [AnTT](https://silentzero.ooo/wiki/systems/antt.html.md): context. AnTT's demo translates a Lean proof of the *Generalized* Riemann Hypothesis from the repository `lsernau/grh-lean`, which credits Alpöge "with Claude" ([Anthropic 2026e: Rattle (repository, research preview)](https://silentzero.ooo/wiki/sources/2026-anthropic-rattle.html.md), `antt/mathlib/README.md`). This statement concerns RH and names no repository; neither source says how the two relate.
- [Proof automation](https://silentzero.ooo/wiki/concepts/proof-automation.html.md): our reading, a case in which several independent checkers, two of them proved, stand behind one very large machine-checked proof; the same pattern AnTT's second kernel aims at, with its proof unpublished.

## For Silent Zero

None directly. No `design/` page changes state.

## Related pages

- [Proof automation](https://silentzero.ooo/wiki/concepts/proof-automation.html.md)
- [AnTT](https://silentzero.ooo/wiki/systems/antt.html.md)
- [Lean](https://silentzero.ooo/wiki/systems/lean.html.md)
- [Rattle](https://silentzero.ooo/wiki/systems/rattle.html.md)
- [Anthropic 2026e: Rattle (repository, research preview)](https://silentzero.ooo/wiki/sources/2026-anthropic-rattle.html.md)
- [Lean (undated): Validating a Lean Proof](https://silentzero.ooo/wiki/sources/nd-lean-validating-proofs.html.md)
