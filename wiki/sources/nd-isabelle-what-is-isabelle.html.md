# Isabelle (undated): What is Isabelle?

> Isabelle’s own description: a generic proof assistant in the LCF approach; release and licence. report, full text.

Source · Draft · updated 2026-12-28 · https://silentzero.ooo/wiki/sources/nd-isabelle-what-is-isabelle.html

The project's own home page and overview page. [Overview](https://isabelle.in.tum.de/overview.html), [home](https://isabelle.in.tum.de/index.html). The overview says it was last updated on 29 February 2024, the home page on 5 October 2026. Both read in full as saved on 28 December 2026.

## What it shows

- **What it is.** "Isabelle is a generic proof assistant": formulas are written in a formal language and proved in a logical calculus. The overview names formal verification of hardware, software, languages and protocols as a main application.
- **Its main form.** Isabelle/HOL, a proving environment for higher-order logic, is its "most widespread instance". Proofs are written in the structured language Isar. Sledgehammer calls external first-order provers.
- **Why own proof procedures do not break it.** Users may write proof procedures in ML "without breaking system soundness", because Isabelle follows "the well-known LCF system approach".
- **Code.** Isabelle/HOL turns executable specifications into SML, OCaml, Haskell and Scala.
- **Origin and state.** First developed at the University of Cambridge and Technische Universität München, now with contributions worldwide. The home page offers Isabelle2026 (October 2026).
- **Licence.** Free, "under a conglomerate of open-source licenses", with the main code base under BSD-style terms. A large collection of proofs is in the Archive of Formal Proofs.

## How

Two pages of the project about itself.

## Limits

The pages report no measurement and name no soundness bugs. They do not mention seL4. The LCF approach is named and not explained.

## Against the wiki

- [Isabelle](https://silentzero.ooo/wiki/systems/isabelle.html.md): the source for what the system is, its licence and its release.
- [seL4](https://silentzero.ooo/wiki/systems/sel4.html.md): related. The seL4 proofs are written in Isabelle/HOL ([seL4, Formal Verification of an OS Kernel](https://silentzero.ooo/wiki/sources/2009-klein-sel4-formal-verification.html.md)).

## For Silent Zero

The tool under seL4's proofs. No `design/` page changes state.

## Related pages

- [Isabelle](https://silentzero.ooo/wiki/systems/isabelle.html.md)
- [seL4](https://silentzero.ooo/wiki/systems/sel4.html.md)
- [seL4, Formal Verification of an OS Kernel](https://silentzero.ooo/wiki/sources/2009-klein-sel4-formal-verification.html.md)
