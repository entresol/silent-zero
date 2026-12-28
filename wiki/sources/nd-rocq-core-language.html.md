# Rocq 9.0 (undated): Reference manual, Core language

> Rocq’s manual on its kernel: tactics build a proof term, the kernel checks its type. report, read in part.

Source · Draft · updated 2026-12-28 · https://silentzero.ooo/wiki/sources/nd-rocq-core-language.html

The opening of the chapter on the core language in the reference manual of Rocq 9.0.0. [Chapter](https://rocq-prover.org/doc/V9.0.0/refman/language/core/index.html). Read in part, as saved on 28 December 2026: the introduction only.

## What it shows

- **The kernel.** "At the heart of the Rocq Prover is the Rocq kernel." Notations and other conveniences are translated into the core language, the Calculus of Inductive Constructions, which is what the kernel understands.
- **Tactics build, the kernel checks.** Tactics build a proof term step by step. The kernel is a type checker: it verifies that the term has the type that corresponds to the theorem.
- **What has to be trusted.** The manual gives this separation as the reason why trust can rest on a small component and not on the whole system, so tactics may contain bugs.

## How

Documentation of the project's own software.

## Limits

The introduction describes the design. It does not say how large the kernel is or list its bugs.

## Against the wiki

- [Rocq](https://silentzero.ooo/wiki/systems/rocq.html.md): the source for what the kernel does.
- [Proof automation](https://silentzero.ooo/wiki/concepts/proof-automation.html.md): consistent with the page's premise that only what the checker accepts counts.

## For Silent Zero

None directly. No `design/` page changes state.

## Related pages

- [Proof automation](https://silentzero.ooo/wiki/concepts/proof-automation.html.md)
- [Rocq](https://silentzero.ooo/wiki/systems/rocq.html.md)
