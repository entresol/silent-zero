# Introducing AlphaProof Code

> Google DeepMind, November 2026: agents wrote over six million lines of Lean on Signal’s protocol code, specifications reviewed by people. report, post only.

Source · Kohli and Chaudhuri 2026 · LLM reviewed · updated 2026-12-20 · https://silentzero.ooo/wiki/sources/2026-deepmind-alphaproof-code.html

Pushmeet Kohli and Swarat Chaudhuri, Google DeepMind blog, 10 November 2026. [Post](https://deepmind.google/blog/introducing-alphaproof-code/). Read from the post as saved on 20 December 2026. The technical paper it links was not read, so `read: partial`.

## What it shows

- **The claim.** AI agents, guided by Google DeepMind researchers, proved "key security properties" of the code underlying the Signal protocol. The post calls it the first time AI has formally verified a widely deployed cryptographic protocol "at this depth", and the first time the implementation of such a protocol has been formally verified by any method.
- **The split of work.** Researchers and several models translated Signal's security goals into formal specifications, "with human experts reviewing every one". Agents powered by Gemini Carbon wrote the proofs, "over six million lines of Lean". Agents then audited the proof and flagged areas for human review, "just one percent of the codebase"; Lean checks the rest.
- **Depth.** The agents proved that "the compiled code" meets properties such as keeping messages protected before and after a temporary compromise of a device, "down to the exact code running on devices".
- **Time.** Four weeks, against years for expert teams, by the post's comparison.
- **A test of discrimination.** Two real, previously fixed bugs were put back into an isolated copy of Signal's code; in both cases the system produced a machine-checked proof that the buggy version was insecure.
- **Artifacts.** The post says the formal verification artifacts are being open-sourced.

## How

A multi-model agent framework; human experts decide what to prove, agents prove it in Lean. The post gives no figures on the trusted specifications or the machine semantics; those would be in the technical paper.

## Limits

The post is a vendor announcement with a quote from Signal's CTO. It names no limits. A careful reader adds: what "compiled code" means, which processor model the proofs rest on and how large the trusted specifications are cannot be read from the post; the paper was not read. Firsts claimed in an announcement are the vendor's own word.

## Against the wiki

- [Proof automation](https://silentzero.ooo/wiki/concepts/proof-automation.html.md): extends it. A second vendor reports AI-written proofs about compiled code at scale, three weeks after Anthropic's October post ([LLMs are making formal software verification feasible at a much larger scale](https://silentzero.ooo/wiki/sources/2026-anthropic-llms-formal-verification.html.md)).
- [Rattle](https://silentzero.ooo/wiki/systems/rattle.html.md): our reading, the nearest peer in method, agents writing machine-checked proofs that reach compiled code; neither source mentions the other.

## For Silent Zero

Support for the paper's Section 2.3 at the level of application code. No `design/` page changes state.

## Related pages

- [Proof automation](https://silentzero.ooo/wiki/concepts/proof-automation.html.md)
- [Lean](https://silentzero.ooo/wiki/systems/lean.html.md)
- [Rattle](https://silentzero.ooo/wiki/systems/rattle.html.md)
- [LLMs are making formal software verification feasible at a much larger scale](https://silentzero.ooo/wiki/sources/2026-anthropic-llms-formal-verification.html.md)
