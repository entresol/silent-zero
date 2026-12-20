# "The seL4 proofs are robust"

> SeL4 news, 18 December 2026: the project’s account of a blog post on its proofs, a vacuous top-level theorem statement fixed, a proof of non-vacuity under way. report, full text.

Source · seL4 news, 18 December 2026 · LLM reviewed · updated 2026-12-20 · https://silentzero.ooo/wiki/sources/nd-sel4-news-proofs-robust.html

News item of the seL4 project, 18 December 2026, on its news page for 2026. [sel4.systems](https://sel4.systems/news/2026.html#12-18). The item is short and was read in full. It is the project's statement about its own proofs; the blog post it answers is not named in it.

## What it shows

- **What the project says happened.** A recent blog post talks about problems in the seL4 proofs. The project calls these potential problems for other settings and not actual problems in the seL4 setting, and says the security and assurance of seL4 and the validity of its proofs are entirely unaffected.
- **How the issues arose.** According to the item, the blog's authors used language models to find and report issues. Many were cosmetic, and most of the others are covered by explicitly stated assumptions of the seL4 proofs about machine operations and the boot process.
- **The one issue it singles out.** The top-level theorem statement was vacuous. The project says this was fixed with minimal effort in minimal time and without any impact on the validity of the proof, and that over a million lines of proof were unaffected. It adds that in a proof written by a language model such an issue could have been serious, and says the proofs survived because the team controls how they are constructed.
- **What it does next.** The verification team is proving that vacuity cannot occur, which the project says will make the proofs safe to combine with third-party work, including model-generated work. Progress is public as pull requests; the item gives no date and no link.

## How

A news item, not a paper: no method, no figures, no link to the blog post, the fix or the pull requests. The wiki's search found no copy of the blog post.

## Limits

The statement is the project's own word on its own proofs. The wiki has not seen the blog post, the reported issues, the fix or the pull requests, so it cannot say how many issues there were, what "vacuous" covered or what the fix changed. What the item calls covered by stated assumptions is a claim about the blog's issues, which the wiki cannot check here. A careful reader adds (inference): the item says the proof of non-vacuity is under way, so as of 18 December 2026 it is not finished.

## Against the wiki

- [Functional correctness](https://silentzero.ooo/wiki/concepts/functional-correctness.html.md): **extends**. The page lists what a correctness proof does not say. This item adds a case the project itself names: a statement of a top-level theorem can be vacuous, and the project is proving that it cannot be.
- [seL4](https://silentzero.ooo/wiki/systems/sel4.html.md): **no change to the proof claims**; the page notes the item. The wiki's statements of what is proved stay as the earlier sources give them.
- [security proofs complete on AArch64](https://silentzero.ooo/wiki/sources/2026-proofcraft-sel4-security-proofs.html.md): **no change**. The item does not mention the AArch64 confidentiality result.

## For Silent Zero

- [The kernel](https://silentzero.ooo/wiki/design/kernel.html.md): **bears on, no change of state**. Our reading: the design rests on seL4's proofs holding as the project states them; the item says they do and that further work is under way. It does not change a state in the table.

## Related pages

- [The kernel](https://silentzero.ooo/wiki/design/kernel.html.md)
- [Functional correctness](https://silentzero.ooo/wiki/concepts/functional-correctness.html.md)
- [Proof automation](https://silentzero.ooo/wiki/concepts/proof-automation.html.md)
- [Rattle](https://silentzero.ooo/wiki/systems/rattle.html.md)
- [seL4](https://silentzero.ooo/wiki/systems/sel4.html.md)
- [security proofs complete on AArch64](https://silentzero.ooo/wiki/sources/2026-proofcraft-sel4-security-proofs.html.md)
- [Three bugs in Anthropic's verified Rattle parser](https://silentzero.ooo/wiki/sources/2026-valauskas-bugs-verified-parser.html.md)
