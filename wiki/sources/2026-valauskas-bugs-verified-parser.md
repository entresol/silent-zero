---
type: source
id: 2026-valauskas-bugs-verified-parser
status: reviewed
read: full
kind: test
sources: [2026-valauskas-bugs-verified-parser]
updated: 2026-12-20
---

# Valauskas 2026: Three bugs in Anthropic's verified Rattle parser

Modestas Valauskas, blog post, 19 December 2026; the post says [[rattle]] was released "yesterday". [Post](https://modulovalue.com/blog/bugs-in-a-verified-parser/). Read in full from the page as saved on 20 December 2026.

## What it shows

Rattle's parser is proved to agree with its specification, a grammar written as an executable program; the parser "appears to do exactly what the specification says", which "just says something slightly different from what its authors probably meant". The author gives three programs that Rattle rejects, each beside a control that differs in a few tokens and is accepted:

1. **A hint before a literal.** An attribute such as `#[allow(unreachable_patterns)]` before a match arm whose pattern is a char, string or byte literal makes the file fail; before a number it passes. The check for stray tokens in a hint also looks at the token after the closing `]`.
2. **A trait named like a contract keyword.** `trait Shown: spec {}` is rejected, `trait Shown: spec + Sized {}` accepted. Words such as `spec` start contract clauses but are ordinary names elsewhere, and after a list of bounds the parser stops at such a word followed by `{`.
3. **A target clause after bounds.** `fn f() -> impl Copy for "x86-64-v3" { .. } { 1 }` is rejected, because after bounds the parser takes any `for` as the start of a higher-ranked bound.

The author's conclusion: "Formal verification proves that a parser does what its specification says. It can't prove that the specification says what its authors meant." An addendum reports that a Hacker News user built the compiler and reproduced all three bugs.

## How

Hand-built pairs of programs that differ minimally, compared against the parser's behaviour; the post does not say how the author found them. The author works on compiler development derived from specifications and reports similar findings in other parsers.

## Limits

What the author says: one can argue the rejected programs are by definition not Rattle; the author calls them bugs because, in the author's view, nobody meant them to be rejected.

A careful reader adds: all three are programs wrongly rejected. None makes Rattle accept a wrong program or prove a false statement, so they concern completeness and intent, not soundness. They are about the parser, which Rattle's threat model counts as part of the trusted front end. The post is one author's, a day after the release by its own account; the author also offers consulting on grammars in the post.

## Against the wiki

- [[functional-correctness]]: confirms, with a new case, the point already there that a proof says nothing about whether the specification is what was wanted.
- [[rattle]]: an independent finding about the release, within days of it.
- [[proof-automation]]: our reading, a gap of the same kind as the vacuous theorem statement that the seL4 news item of 18 December reports ([[nd-sel4-news-proofs-robust]]). In both cases the checker did its work, and the statement still had to be read by someone who knew what was meant.

## For zOS

No `design/` page changes state. Our reading: the [[broker]]'s policy language, if it is ever specified and proved, would face the same gap between specification and intent; the paper's rule to label what is proved does not close that gap.
