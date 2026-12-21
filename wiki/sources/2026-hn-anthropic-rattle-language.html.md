# "Anthropic's Rattle Language"

> The main Hacker News thread on Rattle: the developers’ answers and the critiques raised. report, in part.

Source · Hacker News 2026 · LLM reviewed · updated 2026-12-20 · https://silentzero.ooo/wiki/sources/2026-hn-anthropic-rattle-language.html

Discussion thread on Hacker News, item 50953345, posted 18 December 2026, linking the [Rattle](https://silentzero.ooo/wiki/systems/rattle.html.md) repository; 808 points when saved on 20 December 2026. [Thread](https://news.ycombinator.com/item?id=50953345). Read in part: the answers of the three developers who posted in the thread and the comments they answer. The wiki uses the thread only to say which critiques were raised and what the developers answered; opinions are attributed as opinions, and commenters are not named.

## What it shows

**What the developers said** (all in the thread, 18 and 19 December):

- They introduced themselves as Rattle's three creators and called the release "a research artifact to share the ideas and seek feedback on the language". Asked about its purpose, one said it is both an academic exercise and a way to gather experience for "future iterations", that "my team is very committed to rattle", and that they would "hopefully have more to share soon"; on governance, "it's just a research preview for now".
- **On the trusted front end.** The semantics are defined on MIR, so "if there's a bug in the frontend where rattle gets mistranslated to the wrong MIR, then we'd be proving (true) theorems about the wrong program". Another developer added that for security what matters is that the contracts reach AnTT intact, and that an incomplete specification is the real risk: "`return 0` is, of course, memory safe, but probably not what you intended to run."
- **On assumptions.** Proving user programs on Linux will always rest on subtle assumptions, such as that nobody touches `/proc/self/mem`; "the goal is to start from an ugly but (hopefully) complete list that we can then mechanically drive down." Weak fairness is assumed at the x86 and MIR levels.
- **On AnTT's soundness.** Agent red-teaming has found many Lean kernel bugs, AnTT's kernel was kept small and close to the theory, and a second kernel "was proven correct using Aeneas (though that proof is unreleased)".
- **On x86.** "We just wanted to pick one for the research preview."
- **On Lean.** Rattle was meant to be as expressive as Rust, with direct memory access and inline assembly, which is "not natural" to add to Lean, though "definitely possible".
- **On embedded use.** A `no_std` subset is designed for but "isn't set up end-to-end yet in the research preview".

**Critiques raised by commenters** (opinions): the compiler's guarantees and the backend theorem's assumptions are hard to evaluate from the documents; proof assistants are the one kind of software that should not be written by models, since they become a root of trust; why a new language and not an extension of Lean; why x86 rather than Arm or RISC-V, which already have formal models; and, from one commenter, that it would be hard to bet on a language whose governance is not yet stated.

## How

A public forum thread; the wiki read the developers' answers and their parent comments from the thread's JSON export.

## Limits

A forum thread, not a publication. Statements by the developers are informal and may not be Anthropic's position. Only part of several hundred comments was read; other critiques may be missing here.

## Against the wiki

- [Rattle](https://silentzero.ooo/wiki/systems/rattle.html.md), [AnTT](https://silentzero.ooo/wiki/systems/antt.html.md), [Rattle's x86 model](https://silentzero.ooo/wiki/systems/rattle-x86-model.html.md): adds the developers' own account of purpose, of the trusted front end and of the unreleased proof of AnTT's second kernel.

## For Silent Zero

None directly. No `design/` page changes state.

## Related pages

- [AnTT](https://silentzero.ooo/wiki/systems/antt.html.md)
- [Rattle](https://silentzero.ooo/wiki/systems/rattle.html.md)
- [Rattle's x86 model](https://silentzero.ooo/wiki/systems/rattle-x86-model.html.md)
- [Verus](https://silentzero.ooo/wiki/systems/verus.html.md)
- [Anthropic 2026e: Rattle (repository, research preview)](https://silentzero.ooo/wiki/sources/2026-anthropic-rattle.html.md)
