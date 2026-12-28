# The zOS wiki – the schema

This file tells Claude Code how to build and keep the zOS wiki. Read it before any work in this directory. People read the wiki; Claude writes it and keeps it in order. The pattern follows Karpathy's "LLM Wiki" (gist, 4 April 2026). The sources stay unchanged, the wiki is a set of linked Markdown pages, and this file holds the rules. When a rule turns out wrong, change it here and say why in the log.

## Where it lives

The wiki is public. It lives in `wiki/` of the public repository and becomes the section `/wiki/` of the project page. It moved here from the team's private research repository on 2026-10-30; the sources it is written from stay there.

So the rules of this repository apply to every page:

- Every claim cites a public source. The reader must be able to find it without access to the private repository.
- Nothing from `naming/`, `notes/`, `audit/` or `digests/` of the private repository, and nothing about people the team is in contact with, appears here. Notes may tell you where to look in a source; the page is written from the source itself.
- No long quotations. Quote a phrase when the exact words matter, and otherwise say it in your own words.
- English, written to the rules in "Writing the paper" in `CONTRIBUTING.md` of the public repository.

## The name

Write the project's name as `zOS`. It is the team's working name; the build of the page replaces it with the public name, today Silent Zero, so a change of name touches one line instead of every page. Quotations keep their own wording.

## Sources

The sources live in the private research repository, usually cloned next to this one as `../silent-zero-research` (from this directory: `../../silent-zero-research`).

- Its `pool.json` is the list of sources and the source of truth for authors, year, title and link. A wiki source page carries the pool id and nothing contradicts the pool.
- The texts are its `papers/<id>.pdf` and `sources/web/<id>--<date>.html`. They never change. Extract text with `pdftotext -layout`; the result goes to `/tmp/wiki-text/<id>.txt`, outside both repositories, so that no source text can be committed by mistake. Only the wiki's own pages cross from the private repository to this one: the pages, `index.md`, the log, `rings.md` and this file. Commit them by name, never a whole directory; the workflow *Build page* fails a pull request in which any commit brings anything else into `wiki/`, a page without front matter, or a page over 20 KB. The texts stay in the private repository; the public one holds only what the wiki says about them.
- A source we can read only in part (abstract, a talk's slides, a press release) can have a page, and the page says so.

## Pages

| Directory | One page per | Holds |
| --- | --- | --- |
| `sources/` | pool entry | what the source shows, how, and its limits |
| `concepts/` | idea | e.g. mixed criticality, WCET, confused deputy, Simplex |
| `systems/` | piece of existing work | e.g. seL4, LionsOS, Microkit, OpenTitan, CHERI, agentOS |
| `design/` | part of the zOS design | which sources carry it, and how well |

Plus `index.md` (the catalogue, read first for every question) and the log (what happened, one file per entry in `log/`; `log.md` holds the entries up to 28 December 2026). The build (`paper/build_wiki.py`, run by `paper/build.sh` and by the workflow *Build page*) renders every page as HTML into `_site/`, which is not committed.

File names are lower case with hyphens. A source page is named by its pool id. Links between pages are `[[name]]` or `[[name|text]]`, so the wiki works in Obsidian and the build of the page can translate them.

Every page starts with front matter:

```yaml
---
type: source | concept | system | design
status: drafted | reviewed | doublechecked
sources: [pool ids this page relies on]
updated: YYYY-MM-DD
---
```

A concept, system or design page also joins the lexicon, the one-line A to Z at `/lexicon/` (`paper/lexicon.py`), which is the wiki's index of terms as well: its letters stand at the top of the wiki's front page and at the foot of every wiki page. If the paper's glossary (`paper/glossary.md`) has the term, the page names it with `glossary: <Term>` and the glossary entry carries the short line (`Short:`); otherwise the page carries it itself as `short:`, at most 50 characters, a plain description without the term. A design page is listed without its article ("Broker" for "The broker"). An abbreviation gets an entry that points to the full term: taken from a term that ends in one, as "Model Context Protocol (MCP)", or given as `abbr: MHS` in the front matter, several separated by commas. The same field takes a short name readers look for, as `abbr: Broker` for "Capability broker". The build warns about a page with neither short line, about a short line that is too long, and about an abbreviation that is a term of its own.

A source page adds `id`, `read: full | partial` and `kind`, which says what kind of evidence the source gives: `proof`, `measurement`, `test`, `progress` (work under way, with a method and results that are not final), `design` (an architecture without results), `survey`, `position` or `report` (news, project pages, vendor statements).

`status` says who has looked at a page, and the page shows it to the reader.

- `drafted`: Claude wrote the page and ran the checks below.
- `reviewed`: a second, independent pass found nothing open. Every figure and every quotation was found in its source, and the page's claims, hedges and inferences were read against the sources. Claude sets it; this is the normal state of a published page, because the team cannot check every page by hand.
- `doublechecked`: a person has also compared the page with its sources. Only a person sets it.

A page is held back as `drafted` only for a reason: a claim stronger than its source that cannot be fixed, a page that rests on the unread part of a source read only in part, or an open team decision. Do not use "verified" for any of these, because in this project that word means formal verification.

### A source page

1. **What it shows.** The claims, each with its figure and where in the source it stands (section, table, page). Separate what the authors measured or proved from what they expect.
2. **How.** Method and setting, in a few sentences: what was built, on which hardware, against what.
3. **Limits.** First what the authors say themselves, then what a careful reader adds, marked as such.
4. **Against the wiki.** For each existing page it touches: does it confirm, extend, contradict or replace what the page says? Link the page.
5. **For zOS.** Which `design/` pages it bears on, and whether it changes their state.

### A concept or system page

What it is in two or three sentences, its state with a date, and the sources that say so. A system page also names its licence and where its code lives. Open questions go at the end.

### A design page

One per part of the design: root of trust, bootloader, kernel, static system, drivers, broker, agents, real-time loops, safety path. Each says what the part must do, what exists, what is proven, tested or assumed and on which sources that rests, and what is still open. When a source contradicts the paper, the page says so and links both.

## Ingest: working in a new source

1. Read the whole text. A source read only in part gets `read: partial`.
2. Write the source page.
3. Compare it with the wiki. This is the point of the exercise. Go through `index.md`, open every page the source touches, and update it: new facts, a newer date, a contradiction stated openly. Do not overwrite an existing claim quietly. If the new source replaces it, say which source is newer and what changed.
4. Create a concept or system page when the source needs one and it does not exist.
   A source the text relies on but the pool lacks goes into the log as a candidate for the pool; the page names it and says it is not yet in the pool.
5. Check facts (below), then style (below).
6. Update `index.md`; a new source goes where its name sorts, not at the end. Write the log entry as a new file ("The log" below).
7. Write the changelog entry as a new file `changelog/<date>-wiki-<topic>.md` in the repository root, one per pull request, with the heading `## <date> · Site`: the sources worked in, the pages created, the pages changed in substance, and new lexicon terms, in one paragraph. It is the one file outside `wiki/` a wiki pull request touches.

## Checking facts

Style and truth are separate checks. A fluent sentence can be wrong, and fluency makes it more believable.

- After writing, check every figure and every claim on the changed pages against the source text once more, from the text and not from memory. A claim without a place in the source is removed or marked as an inference.
- Keep the source's hedges. Summaries drift stronger than their sources: "much" becomes "most", "there is hope" becomes "the way", a result "on RISC-V" loses its platform, and of two alternatives the authors name only one survives. The first fact check of this wiki found all four.
- Every inference is marked as such ("Our reading", "A careful reader adds"), also when it sits in a section about the source.
- A detail taken from another source (a venue, a date) names that source.
- Compare the changed pages with their previous version. No source, figure or link may get lost.
- When the ingest runs without a person, a second agent with fresh context does this check. It gets only the source text and the changed pages, so the draft's reasoning cannot lead it.

## Checking style

Run `slop_lint.py` and `vorfeld.py` from `paper/tools/` of the public repository on every changed page, and the Textwerkstatt skill where it is available. `vorfeld.py` needs spaCy; run it with the `uv run` command in its docstring, which needs no installation. It reports the words before the main verb; sentences joined by semicolons and list items merged by the extraction give false hits, so read its worst list and fix the real ones, mostly sentences without a verb. Strip the front matter first; `slop_lint.py` reads its `key: value` lines as colon turns. Colons that introduce a list or a table row are fine; a bold label with a colon at the start of every item is the pattern to avoid. Write a changed page anew from its facts; do not patch it sentence by sentence.

## When to stop and ask

Some decisions are not Claude's alone. Do not decide them; stop, leave the page as `drafted` without the change in question, and put the question to the team: in the session if a person is there, otherwise in the pull request under the heading **Needs a decision**.

A question that outlives its pull request is lost once the pull request is merged. So each question under **Needs a decision** also becomes an issue in this repository with the label `needs-decision`: one question per issue, with the page or the section of the paper it concerns and a link to the pull request. Whoever decides closes the issue and says how. The issue is public, so it holds only what the pull request may hold.

- A source contradicts a claim in the paper, or changes the state of a `design/` page from proven to tested or assumed, or the other way round.
- Two sources contradict each other and neither is clearly newer or better.
- A source's standing is unclear: withdrawn, disputed, or only the vendor's own word on a figure that matters.
- Whether a source belongs in the wiki at all, when it touches the project's scope or a sensitive field (weapons, surveillance, named people).
- A page would describe the intent of a person or group, beyond what they published.
- Anything else where you notice you are about to choose a position for the project.

## The daily run

The routine "Silent Zero research pool – daily" works the wiki in two ways. On Mondays it starts with the lint ("Lint" below). Each source it adds to the pool is worked in on the same day, following "Ingest" above. Then it takes up to three sources from the backlog in `rings.md`, in the order of the rings, top to bottom, and marks them done there. Its wiki changes and their changelog entry come as a pull request to this repository; pool entries and digests go to the private one. Each ingest gets the fact check by a second agent with fresh context. The pull request lists the pages it touched and every open question under **Needs a decision**. Decided on 2026-10-31: the routine merges its own wiki pull request, and so does a session that works through the rings, so its pages go live the same day, when three things hold: every page it created or changed is `reviewed`, no question under **Needs a decision** concerns a wiki page, and the latest run of the workflow *Build page* on the pull request has succeeded on the pull request's last commit. A question about the paper alone does not hold the merge back, because the wiki does not change the paper. Otherwise the pull request stays open for the team. It merges with squash, so that nothing a branch carried on its way stays in the public history.

Open decisions limit new work. Before it takes sources from the backlog, the run counts the open issues labelled `needs-decision`. If there are more than five, it works in only the sources it added to the pool that day, takes nothing from `rings.md`, and says so in its pull request. The backlog waits until the team has decided enough to bring the count down to five. The limit is a first try, decided on 2026-11-02; the team may change it.

## Rings

`rings.md` holds the order in which the pool is worked in: from the sources the design rests on outwards, in waves. The rings are a guide to the order, not a gate: when one ring is done, the work continues with the next. The team may reorder them at any time.

## The log

One entry per ingest, rule, query worth keeping or lint pass, each a new file `log/YYYY-MM-DD-<kind>-<topic>.md`, so that two pull requests never write to the same place. Do not add to `log.md`. The heading has a fixed form so it can be searched:

```
## [YYYY-MM-DD] ingest | <pool id>
```

Then two or three lines: pages created, pages changed, questions raised.

## Lint

The lint keeps the wiki in order as it grows. It has two halves.

The mechanical half is `paper/wiki_lint.py`. It finds links to pages that do not exist, pages missing from `index.md`, pages no other page links to, sources named in front matter without a page, and `drafted` pages not updated for more than 30 days. The build runs it and prints what it finds as warnings; `python3 paper/wiki_lint.py` on its own exits with 1 when it finds anything. Fix what it finds in the pull request that caused it.

The reading half needs the pages themselves. The daily run does it on Mondays, before it works in any source, and a session may do it at any time. It runs `wiki_lint.py`, then reads the wiki for:

- contradictions between pages,
- claims a newer source in the wiki has replaced,
- concepts or systems used on several pages without a page of their own,
- places where a page names another page's subject without linking it,
- `drafted` pages whose reason for being held back no longer holds.

What has a clear answer in the sources it fixes in its wiki pull request: a missing link, a date or figure a newer source has replaced, a page for a concept several pages need, written by "Ingest". A contradiction it cannot settle from the sources, and anything under "When to stop and ask", goes under **Needs a decision** and into an issue. Each lint pass gets one entry in the log, `## [YYYY-MM-DD] lint`, with what it found, what it fixed and what it left open; a pass that finds nothing says so in one line.
