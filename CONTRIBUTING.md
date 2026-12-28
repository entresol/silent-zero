# Contributing

How we work on Silent Zero, for everyone who changes and commits here, people and AI assistants alike. This repository is public, and so is everything in it: the page is built from `main` and published at every change.

## What lives where

- `paper/`: the paper's source (`src.md`), its glossary and the build for PDF and page. See [`paper/README.md`](paper/README.md).
- `changelog/`: what changed in substance, one file per entry; `CHANGELOG.md` holds the entries up to 28 December 2026. The build reads both and takes the current paper version from them.
- `loader/`, `splash/`: the first code, a loader and its boot screen, with their own READMEs and tests.
- `review/`: reviews of earlier drafts.
- `assets/`: fonts and images for the page.
- `versions/`: the PDF of every published paper version.
- Generated, never edited and never committed: the site in `_site/`, with the page, the wiki's HTML, the lexicon, the search index and `silent-zero.pdf`. `.gitignore` lists what the build generates.

## Workflow

1. Branch from an up-to-date `main`, named by area: `paper/…`, `site/…`, `project/…`, `loader/…`.
2. One topic per pull request. `main` accepts changes only through pull requests, because every merge is published at once; GitHub rejects direct pushes, with the one exception in point 4. The core group, the paper's authors, has write access and merges. Everyone else works from a fork and opens a pull request from there.
3. A member of the core group may merge their own pull request for typos, wording in the changelog, links and formatting. Claims in the paper, a new version, changes to the build or the design, and anything that touches a source get a second pair of eyes first.
4. A minifix goes straight to `main`, without a pull request: a typo, a broken link, formatting, an outdated path or name. It changes no claim, no source and no behaviour, and it leaves the files the page is built from alone (`paper/`, `changelog/`), because only a pull request is built and checked before it is published. For now only the repository's admins may push directly; GitHub lets them past the rule, and force pushes and deleting `main` stay blocked for everyone. The first line of the commit starts with `Minifix:`, so `git log --grep '^Minifix:'` lists them all. In doubt, it is not a minifix.
5. The site is built from the sources, and nothing the build generates is committed, so pull requests do not conflict over it. The workflow *Build page* builds every pull request as it would look merged into `main`; wait for its green check before merging. After the merge it builds `main` and publishes the result, which takes a few minutes. If that build fails, the site stays as it was. To see a change yourself, run `paper/build.sh` and serve `_site/`, for example with `python3 -m http.server -d _site`.
6. Commit messages in English. First line: area and what changed (`Site: contents menu on narrow screens`, `Version 2026-10-23-v0.11: a glossary of 38 terms`). Body: why, and how it was checked.

## Versions and the changelog

- **One file per entry**, so that two pull requests never write to the same place: `changelog/YYYY-MM-DD-<area>-<topic>.md`, with the entry's heading and one paragraph. Do not add to `CHANGELOG.md`.
- **A change to the paper's text is a new paper version.** Add an entry `## YYYY-MM-DD-vX.Y · Paper`; the build prints that version on the paper and the page and writes `versions/zos-zero-os-YYYY-MM-DD-vX.Y.pdf`. Commit that PDF with the version; if it is missing, the workflow adds it to the pull request.
- **A published version never changes.** Once a version's PDF is on `main`, the build leaves it as it is and warns if the paper it just built differs. That warning means: add a new version.
- **Changes without a new paper version** (the page, the project) get an entry with only their date: `## YYYY-MM-DD · Site` or `· Project`.
- **What goes in:** what a reader or contributor notices or needs to know. Typos, small layout fixes and build internals stay in the commit history.
- **Only the public project.** The changelog describes this repository and nothing else.

## Writing the paper

- English only, in plain words. The page around it may be translated later; the paper is not.
- Every factual claim has a source in References (author, year), and the source says what we cite it for. Check it before citing; prefer the primary source.
- Say how we know: *proven* only for a machine-checked proof, *tested* for what was shown under defined load or attack, *assumed* for what is simply trusted. Goals are named as goals.
- Dates are absolute ("the third quarter of 2028", not "in two years").
- A new technical term that a reader may not know gets an entry in `paper/glossary.md`.
- The text explains a term where the reader first meets it. The glossary and the links on the page help only readers who look a term up, and the PDF has no links.
  - An abbreviation is spelled out at its first use anywhere, In brief and Abstract included: "worst-case execution time (WCET)". Its glossary term then reads `Worst-case execution time (WCET)`, which is how the check below recognises it. Names that readers know as names, such as RISC-V or CHERI, need a few words on what they are instead.
  - Every other term gets a short explanation at its first use in the body, from the Prologue on. In brief and the Abstract may use a term unexplained, so that they stay short.
  - `python3 -I paper/tools/glossary_check.py` checks the abbreviations and prints every term's first use in the body for a reader to judge.

### Sentences

Most of the text here is written with AI, and readers notice machine prose quickly. Its worst habit is not a word or a punctuation mark. It is the sentence that tells the reader only at its end what it is about. Gopen and Swan described the rule against it in 1990 (*The Science of Scientific Writing*, American Scientist 78).

- Start with what the sentence is about. Write "A care robot needs an agent that …", not "An agent that … is what a care robot needs".
- Bring the verb early. Do not build the subject from a chain of nouns, clauses and asides.
- Make one statement per sentence, then start the next one.
- Let people or things act ("we", "the agent", "the kernel"). Avoid sentences in which the system acts like a person ("Silent Zero asks for").
- Long sentences are fine when subject and verb come first. A text made only of short sentences reads like a machine, too.
- Use the figures that give machine prose away sparingly: the colon that reveals ("claim: explanation"), the contrast "X, not Y", the aphorism that closes a paragraph.

To change a section, list its facts first (the order of the argument, every claim with its figure and source) and write the section anew in one go. Repairing it sentence by sentence leaves a patchwork that readers notice. Then check that no source and no figure got lost.

Two scripts in `paper/tools/` measure a draft. They only warn. Whether a sentence works is still for a reader to judge.

- `slop_lint.py FILE [--section "Heading"]` counts the figures above per 1000 words and lists every hit. It needs only Python.
- `vorfeld.py FILE` shows, for every sentence, how many words come before the main verb, and lists the worst ones. It needs spaCy; the exact command is at the top of the file.

## What never goes into this repository

Internal material stays in the team's private repository: research notes, papers we may not redistribute, contacts, and trademark work. Until October 2026 the project was called zOS. The page is served at silentzero.ooo; the domain is set in `CNAME` and changes only through a pull request.

## Licences

Code, including the build scripts: BSD-2-Clause, with an `SPDX-License-Identifier` line at the top of each new file. Paper, texts and figures: CC BY 4.0. By contributing, you agree that your contribution is published under these licences.
