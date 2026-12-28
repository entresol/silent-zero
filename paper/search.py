#!/usr/bin/env python3
# SPDX-License-Identifier: BSD-2-Clause
"""The site search: writes /search/ from the finished pages, so every address and anchor in the index exists.

search/pages.json  one entry per wiki page, section of the paper, glossary term and door: what a hit shows, titles, headings
search/words.txt   every word of the text, one line per word: word, tab, then five characters per page it is on
search/search.js, search.css  copies of paper/search.js and paper/search.css

A page loads none of this until a reader opens the search (OPENER below). Both index files have one entry per line, and a
page's key depends only on its address, so a changed page changes only its own words and the repository grows slowly."""
import base64
import hashlib
import html
import json
import re
import shutil
import unicodedata
from collections import Counter, defaultdict
from pathlib import Path

import glossary

# The buttons are hidden until this script runs: without JavaScript the lexicon stays the way in.
LENS = ('<svg class="sr-lens" viewBox="0 0 20 20" width="1em" height="1em" fill="none"'
        ' stroke="currentColor" stroke-width="1.6" stroke-linecap="round" aria-hidden="true"><circle cx="8.5" cy="8.5" r="5.75"/><path d="M12.8 12.8 17.5 17.5"/></svg>')
BUTTON = f'<button type="button" class="sr-open" hidden>{LENS}<span>Search</span></button>'
OPENER = """<script>
// the search (paper/search.js) is fetched when it is first opened, never before
(() => {
  let ready;
  function open() {
    if (typeof setMenu === 'function' && isOpen()) setMenu(false);
    ready ??= import('/search/search.js').catch(() => { ready = undefined; location.href = '/lexicon/'; });
    ready.then(m => m?.open());
  }
  document.querySelectorAll('button.sr-open').forEach(b => { b.hidden = false; b.addEventListener('click', open); });
  addEventListener('keydown', e => { if ((e.metaKey || e.ctrlKey) && !e.shiftKey && !e.altKey && e.key.toLowerCase() === 'k') { e.preventDefault(); open(); } });
})();
</script>"""

# left out of the index; paper/search.js leaves the same words out of a query
STOP = set("a an and are as at be but by for from has have if in into is it its no not of on or so such than that the their then "
           "there these they this to was were which will with".split())
TEMPLATE = {"What it shows", "How", "Limits", "Against the wiki", "For zOS", "For Silent Zero", "Open", "Related"}   # on most pages, so they find nothing
INLINE = "a|abbr|b|code|em|i|q|s|small|span|strong|sub|sup|u"


def words(text):
    """Lower case, accents removed, split at everything that is not a letter or digit: the same rule as in paper/search.js."""
    text = "".join(c for c in unicodedata.normalize("NFKD", text) if not unicodedata.combining(c)).lower()
    return [w for w in re.findall(r"[a-z0-9]+", text) if len(w) > 1 and w not in STOP]


def plain(markup):
    markup = re.sub(r"<(script|style|svg)\b.*?</\1>", " ", markup, flags=re.S)
    markup = re.sub(rf"</?(?:{INLINE})\b[^>]*>", "", markup)
    return re.sub(r"\s+", " ", html.unescape(re.sub(r"<[^>]+>", " ", markup)).replace("\u00ad", "")).strip()


def article(path):
    return re.search(r"<article>(.*)</article>", path.read_text(encoding="utf-8"), re.S).group(1)


def headings(markup):
    found = [(plain(t), i) for i, t in re.findall(r'<h[23][^>]*\bid="([^"]+)"[^>]*>(.*?)</h[23]>', markup, re.S)]
    return [[t, i] for t, i in found if t not in TEMPLATE]


def cut(text, limit=170):
    return text if len(text) <= limit else text[:limit].rsplit(" ", 1)[0].rstrip(" ,;:.") + " …"


def build(root, wiki_pages, lexicon_entries, doors):
    """wiki_pages: (url, kind, title, line, authors); lexicon_entries: lexicon.collect(); doors: (url, title, line)."""
    names = defaultdict(set)   # other names a page or term is looked up by: abbreviations and the lexicon's own term
    by_term = {e["term"]: e for e in lexicon_entries if not e.get("see")}
    for e in lexicon_entries:
        full = by_term.get(e.get("see", e["term"]), {})
        for target in (full.get("wiki"), full.get("glossary")):
            if target:
                names[target].add(e["term"])
    docs = []   # url, kind, title, line, authors, other names, headings, text
    for url, kind, title, line, by in wiki_pages:
        body = re.split(r'<h2 id="(?:page-sources|related-pages)">', article(root / url.lstrip("/")))[0]   # lists of other pages
        docs.append((url, kind, title, line, by or "", names[url], headings(body), plain(body)))
    for url, title, line in doors:
        body = article(root / url.strip("/") / "index.html")
        docs.append((url, "Start here", title, line, "", set(), headings(body), plain(body)))
    for _, terms in glossary.parse(root / "paper" / "glossary.md"):
        for e in terms:
            text = plain(f"{e['meaning']} {e['role']}")
            docs.append((f"/#{e['id']}", "Glossary", e["term"], e.get("short") or cut(text), "", names[e["id"]], [], text))
    parts = re.split(r'(?=<h2[^>]*\bid=")', article(root / "index.html"))[1:]
    for part in parts:
        anchor, title = re.match(r'<h2[^>]*\bid="([^"]+)"[^>]*>(.*?)</h2>', part, re.S).groups()
        if anchor in ("glossary", "changes"):   # the terms are entries of their own; the changes repeat the wiki and the paper
            continue
        text = plain(part.split("</h2>", 1)[1])
        docs.append((f"/#{anchor}", "Paper", plain(title), cut(text), "", set(), headings(part.split("</h2>", 1)[1]), text))

    keys, entries, index = {}, [], defaultdict(list)
    for url, kind, title, line, by, other, heads, text in sorted(docs):
        key = base64.b64encode(hashlib.sha256(url.encode()).digest(), b"-_")[:4].decode()
        if key in keys:
            raise SystemExit(f"search: {url} and {keys[key]} have the same key; lengthen it here and in search.js")
        keys[key] = url
        entries.append([key, url, kind, title, line, by, " · ".join(sorted(other - {title})), heads])
        for w, n in Counter(words(" ".join([title, line, by, *other, text]))).items():
            index[w].append(key + str(min(n, 9)))
    out = root / "search"
    out.mkdir(exist_ok=True)
    dump = lambda e: json.dumps(e, ensure_ascii=False, separators=(",", ":"))
    (out / "pages.json").write_text("[\n" + ",\n".join(map(dump, entries)) + "\n]\n", encoding="utf-8")
    (out / "words.txt").write_text("".join(f"{w}\t{''.join(sorted(k))}\n" for w, k in sorted(index.items())), encoding="utf-8")
    for f in ("search.js", "search.css"):
        shutil.copy(root / "paper" / f, out / f)
    print(f"search: {len(entries)} entries, {len(index)} words")
