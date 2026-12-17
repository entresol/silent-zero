# SPDX-License-Identifier: BSD-2-Clause
"""The lexicon: one line per term, collected from the glossary and the wiki, nothing written for it alone.

A glossary entry joins with a fourth line `Short: ...`. A wiki concept, system or design page joins with `short:` in its
front matter, or, if the term has a glossary entry, links to it with `glossary: <Term>` and takes the short line from there.
Each entry then points to the glossary (G) and the wiki (W) wherever it has a place there. An abbreviation gets an entry of
its own that points to the full term: taken from a term that ends in one, as "Model Context Protocol (MCP)", or from
`abbr:` in a page's front matter."""
import re
from pathlib import Path

import glossary

LIMIT = 50   # characters of a short line
KINDS = ("concept", "system", "design")   # the wiki pages that join the lexicon


def slug(term):
    return "lx-" + re.sub(r"[^a-z0-9]+", "-", term.lower()).strip("-")


def _front(text):
    m = re.match(r"---\n(.*?)\n---\n", text, re.S)
    return dict(re.findall(r"^(\w+):\s*(.*)$", m.group(1), re.M)) if m else {}


def collect(root):
    """Returns (entries, problems); an entry has term, short, glossary (anchor or None) and wiki (url or None)."""
    root = Path(root)
    entries, problems = {}, []
    for _, es in glossary.parse(root / "paper" / "glossary.md"):
        for e in es:
            if e.get("short"):
                entries[e["term"]] = {"term": e["term"], "short": e["short"], "glossary": e["id"], "wiki": None}
    for f in sorted((root / "wiki").glob("*/*.md")):
        meta = _front(f.read_text(encoding="utf-8"))
        if meta.get("type") not in KINDS:
            continue
        url = "/" + f.relative_to(root).with_suffix(".html").as_posix()
        if meta.get("glossary"):
            term = meta["glossary"].strip()
            if term in entries:
                entries[term]["wiki"] = url
                entries[term].setdefault("abbr", []).extend(a.strip() for a in meta.get("abbr", "").split(",") if a.strip())
            elif meta.get("short"):
                problems.append(f"{f.name}: glossary term '{term}' has no Short line, the page's own is not used")
            continue
        if meta.get("short"):
            title = re.search(r"^# (.+)$", f.read_text(encoding="utf-8"), re.M)
            term = title.group(1).strip() if title else f.stem
            if meta["type"] == "design":   # "The broker" is listed as "Broker"
                term = re.sub(r"^The ", "", term)
                term = term[:1].upper() + term[1:]
            if term in entries:   # a glossary term of the same name: the page joins it
                if entries[term]["wiki"]:
                    problems.append(f"{f.name}: '{term}' already has a wiki page in the lexicon")
                else:
                    entries[term]["wiki"] = url
                continue
            entries[term] = {"term": term, "short": meta["short"].strip(), "glossary": None, "wiki": url,
                             "abbr": [a.strip() for a in meta.get("abbr", "").split(",") if a.strip()]}
    for _, es in glossary.parse(root / "paper" / "glossary.md"):
        problems += [f"glossary: '{e['term']}' has no Short line" for e in es if not e.get("short")]
    for f in sorted((root / "wiki").glob("*/*.md")):
        meta = _front(f.read_text(encoding="utf-8"))
        if meta.get("type") in KINDS and not (meta.get("short") or meta.get("glossary")):
            problems.append(f"wiki/{f.parent.name}/{f.name}: neither short: nor glossary: in its front matter")
    for e in entries.values():
        if len(e.get("short", "")) > LIMIT:
            problems.append(f"{e['term']}: short line has {len(e['short'])} characters, more than {LIMIT}")
    for e in list(entries.values()):   # abbreviations point to the full term
        e["id"] = slug(e["term"])
        m = re.search(r"\(([A-Z][A-Za-z0-9-]*)\)$", e["term"])
        for a in ([m.group(1)] if m else []) + e.get("abbr", []):
            if a in entries:
                if not entries[a].get("see"):
                    problems.append(f"abbreviation '{a}' of '{e['term']}' is a term of its own")
                continue
            entries[a] = {"term": a, "see": e["term"], "see_id": slug(e["term"]), "id": slug(a)}
    out = sorted(entries.values(), key=lambda e: re.sub(r"[^a-z0-9]", "", e["term"].lower()))
    return out, problems


def letter(e):
    c = re.sub(r"[^A-Za-z]", "", e["term"])[:1].upper()
    return c or "#"


def az_bar(entries, base):
    """The A-Z line; letters with entries link to base#<letter>."""
    have = {letter(e) for e in entries}
    cells = [f'<a href="{base}#{c.lower()}">{c}</a>' if c in have else f'<span aria-hidden="true">{c}</span>'
             for c in "ABCDEFGHIJKLMNOPQRSTUVWXYZ"]
    return '<nav class="az" aria-label="Lexicon A to Z">' + "".join(cells) + "</nav>"
