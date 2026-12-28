# The paper's source

`src.md` is the paper. Everything else here turns it into the PDF and the landing page.

```
./build.sh      # needs Python 3 and pdfLaTeX; writes the site to ../_site/ and a new version's PDF to ../versions/
```

- `src.md`: the text, in Markdown. Edit this, nothing generated.
- `build_paper.py`: Markdown to LaTeX (two-column A4); `build.sh` runs pdfLaTeX twice on the result.
- `build_site.py`, `site.css`: the landing page. Navigation: on wide screens the contents stay in a sticky column; below 76rem a menu button at the top left opens them as a panel (a few lines of script; without JavaScript the button stays hidden). Both lead with a link back to the top. The list of changes at the end comes from `../CHANGELOG.md`.
- `changelog.py`: reads `../changelog/` and `../CHANGELOG.md`; the newest paper version in it is the one printed on the paper and the page, with its date.
- `glossary.md`: the glossary, one entry per term; `glossary.py` turns it into the appendix and the term links on the page.
- `tools/`: scripts that check a draft: `slop_lint.py` and `vorfeld.py` measure it for machine prose, `glossary_check.py` checks that terms are explained where a reader first meets them. See "Writing the paper" in `../CONTRIBUTING.md`. The build does not use them.
- `figs.py`: draws Figures 1 and 2 as SVG and HTML; `figshot.py` turns the HTML into the PNGs in `figs/` (needs Playwright). The PNGs are committed, so `build.sh` does not need either.

Every published version is kept as `../versions/zos-zero-os-YYYY-MM-DD-vX.Y.pdf`; on the site, `silent-zero.pdf` is always the newest, and `zos-zero-os.pdf`, the same file under its old name, stays for existing links. Once a version's PDF is on `origin/main`, the build keeps it unchanged and warns if the paper it built differs; a changed paper needs a new version in `../changelog/`. The check needs `pdftotext` (Poppler, like `pdfinfo`).

Licence: the build scripts are BSD-2-Clause. The text and figures: [CC BY 4.0](../LICENSE-CC-BY-4.0.txt).

## For search engines and assistants

`robots.txt` is written by hand and allows everything. `build_wiki.py` writes `sitemap.xml`, `llms.txt` (format: https://llmstxt.org/), `llms-full.txt` (the paper, the doors and every wiki page in one Markdown text), `index.html.md` (the paper's source as Markdown), `404.html` and, beside every wiki page, its clean Markdown version `page.html.md` (public name, links to the other pages' Markdown). Do not edit these by hand; change the source and run `paper/build.sh`. `build_site.py` adds the canonical address and the JSON-LD to the paper's page.

## The activity band

`pulse.py` writes the band of latest changes under the header and the date in the header's "latest changes" link, from the changelog and the wiki's log: the date of the newest change, a 28-day strip ending on it, and the newest change of each area (paper, wiki, project). It reads no clock, so the build stays reproducible; do not edit the band by hand.

## The two doors: Use and Devel

`search.py` writes the site search into `search/` from the finished pages: `pages.json` (titles, lines, headings) and `words.txt` (every word and the pages it is on), with copies of `search.js` and `search.css`. A page fetches them only when a reader opens the search, and the query stays in the browser. The buttons are hidden without JavaScript; the lexicon is then the way in. Both index files have one entry per line and a page keeps its key, so a changed page changes only its own words. `search.py` and `search.js` split text into words by the same rule and leave out the same common words; change both together.

`sheets.json` holds the contents of the two doors, about a dozen points each with a status (*available now*, *in progress*, *planned*, *open question*); English only for now. `sheets.py` turns it into HTML and Markdown, `build_wiki.py` writes the real pages `use/` and `devel/` (with a Markdown version each, and entries in `sitemap.xml` and `llms.txt`), and `build_site.py` puts the tabs on the start page. `sheets.js` lays a page over the start page as a sheet when a tab is clicked; without JavaScript the tab is a link to the page. The address of an open sheet is `/#use` or `/#devel`. A point may only say *available now* if it links to something that exists today; the build refuses it otherwise. Change the texts in `sheets.json`, not in the generated pages.
