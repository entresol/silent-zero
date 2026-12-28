#!/usr/bin/env python3
# SPDX-License-Identifier: BSD-2-Clause
"""Builds the wiki's pages (wiki/**/*.html) from its Markdown, in the style of the landing page.

The Markdown in wiki/ is the source; Claude writes it to the rules in wiki/CLAUDE.md. This script only renders it:
[[links]] become links, the working name zOS becomes the public name, and every page shows its status and the pages
that link to it. Pages without a type (the schema, the log, the rings) stay Markdown on GitHub."""
import hashlib
import html as _h
import json
import re
import subprocess
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import changelog
import lexicon
import search
import sheets
import wiki_lint

PUBLIC_NAME = "Silent Zero"           # the one place the wiki's working name zOS is translated
root = Path(sys.argv[1]) if len(sys.argv) > 1 else Path(__file__).resolve().parent.parent
# the same version as on the main page (build_site.py): a changed icon gets a new address, so browsers fetch it
iv = hashlib.sha256(b"".join((root / f).read_bytes() for f in ("favicon.ico", "assets/favicon.svg", "assets/apple-touch-icon.png"))).hexdigest()[:8]
wiki = root / "wiki"
REPO = "https://github.com/entresol/silent-zero"
SITE = "https://silentzero.ooo"
# who publishes the site, for the structured data: the account the repository belongs to, no personal names
PUBLISHER = {"@type": "Organization", "@id": SITE + "/#publisher", "name": "entresol", "url": "https://github.com/entresol"}

GROUPS = [("design", "Design", "The parts of the design: what each must do, what exists, and what is proven, tested or assumed."),
          ("concept", "Concepts", "The ideas the design relies on."),
          ("system", "Systems", "Existing work the design builds on or draws from."),
          ("source", "Sources", "One page per source: what it shows, how, and its limits.")]
GROUP_NAME = {k: n for k, n, _ in GROUPS}
# the lexicon is the A to Z of the wiki as well: its letters stand on every wiki page (lexicon.py)
lx, lx_problems = lexicon.collect(root)
AZ_BAND = ('<section class="az-band" aria-label="Lexicon"><div><a class="az-title" href="/lexicon/">Lexicon</a>'
           + lexicon.az_bar(lx, "/lexicon/") + search.BUTTON + "</div></section>")
STATUS = {"drafted": "Draft", "reviewed": "LLM reviewed", "doublechecked": "Human curated"}

def front(text):
    m = re.match(r"---\n(.*?)\n---\n", text, re.S)
    meta = dict(re.findall(r"^(\w+):\s*(.*)$", m.group(1), re.M)) if m else {}
    return meta, text[m.end():] if m else text

pages = {}
for f in sorted(wiki.rglob("*.md")):
    meta, body = front(f.read_text(encoding="utf-8"))
    if meta.get("type") not in GROUP_NAME and f.name != "index.md":
        continue
    name = f.stem
    url = "/wiki/" if f.name == "index.md" and f.parent == wiki else "/" + f.relative_to(root).with_suffix(".html").as_posix()
    srcs = re.findall(r"[\w.-]+", meta.get("sources", "").strip("[]"))
    title = re.search(r"^# (.+)$", body, re.M)
    t = title.group(1).strip() if title else name
    by = None
    m = re.match(r"^(.+? (?:\d{4}|\(n\.d\.\))): (.+)$", t) if meta.get("type") == "source" else None
    if m:   # "Klein et al. 2009: seL4, ..." shows the topic first; the authors go to the meta line
        by, t = m.group(1), m.group(2)
    pages[name] = {"file": f, "meta": meta, "body": body, "url": url, "n_sources": len(srcs), "srcs": srcs, "title": t, "by": by}
pages["index"]["meta"]["updated"] = max(p["meta"].get("updated", "") for p in pages.values())   # the newest page's date

# the catalogue's one-line descriptions double as each page's subtitle
index_md = pages["index"]["body"]
desc = {m.group(1): m.group(2).strip() for m in re.finditer(r"^- \[\[([^\]|]+)\]\] · (.+)$", index_md, re.M)}
desc = {k: re.sub(r"\s*\d+ sources?\.$", "", v) for k, v in desc.items()}   # the count is in the meta line

def public(s):
    """The working name becomes the public name, in text only."""
    return re.sub(r"(?<![\w/-])zOS(?![\w-])", PUBLIC_NAME, s)

# every page's links, collected before any page is written, so each page knows who links to it
LINK = re.compile(r"\[\[([^\]|]+)(?:\|([^\]]+))?\]\]")
links_out = {n: {m.group(1).strip() for m in LINK.finditer(p["body"])} & set(pages) - {n, "index"}
             for n, p in pages.items() if n != "index"}
linked_from = {n: {m for m, out in links_out.items() if n in out} for n in pages}
def md_url(url):
    """The clean Markdown version of a page sits beside it: page.html.md (llmstxt.org)."""
    return url + "index.html.md" if url.endswith("/") else url + ".md"

def wikilinks(md, here, markdown=False):
    def rep(m):
        target, text = m.group(1).strip(), (m.group(2) or "").strip()
        p = pages.get(target)
        if not p:   # wiki_lint reports it
            return text or target
        by = f" ({p['by']})" if here == "index" and not text and p["by"] else ""   # the catalogue keeps who wrote it
        return f"[{text or p['title']}]({SITE + md_url(p['url']) if markdown else p['url']}){by}"
    return LINK.sub(rep, md)

def to_html(md):
    out = subprocess.run(["pandoc", "-f", "markdown-yaml_metadata_block", "-t", "html5", "--wrap=none"],
                         input=md, capture_output=True, text=True, check=True).stdout
    out = re.sub(r'<a href="(https?://[^"]+)"', r'<a href="\1" rel="noopener" target="_blank"', out)
    out = out.replace("<table>", '<div class="table-wrap wide"><table>').replace("</table>", "</table></div>")
    def label_table(m):   # phones show each row as a card; the cells carry their column's name
        t = m.group(0)
        heads = [re.sub("<[^>]+>", "", h).strip() for h in re.findall(r"<th[^>]*>(.*?)</th>", t, flags=re.S)]
        def lab_row(r):
            cells = iter(heads)
            return re.sub(r"<td([^>]*)>", lambda c: f'<td{c.group(1)} data-label="{_h.escape(next(cells, ""))}">', r.group(0))
        return re.sub(r"<tr.*?</tr>", lab_row, t, flags=re.S)
    out = re.sub(r"<table>.*?</table>", label_table, out, flags=re.S)
    segs = re.split(r"(<[^>]+>)", out)
    return "".join(s if s.startswith("<") else public(s) for s in segs)

def date(iso):
    y, m, d = iso.split("-")
    return f"{int(d)} {['Jan','Feb','Mar','Apr','May','Jun','Jul','Aug','Sep','Oct','Nov','Dec'][int(m) - 1]} {y}"

css = (root / "paper" / "site.css").read_text(encoding="utf-8")
css = "\n".join(l for l in css.splitlines() if "SPDX-License-Identifier" not in l)
css = css.replace("url(assets/", "url(/assets/")

SCRIPT = """<script>
// narrow screens: the menu button opens the contents as a panel; while it is open the page behind it is inert
const menu = document.querySelector('button.menu'), toc = document.getElementById('toc');
const behind = document.querySelectorAll('header.hero, article, footer');
const isOpen = () => menu.getAttribute('aria-expanded') === 'true';
function setMenu(open) {
  menu.setAttribute('aria-expanded', open);
  document.documentElement.classList.toggle('menu-open', open);
  behind.forEach(el => el.inert = open);
  if (open) toc.querySelector('a').focus();
}
menu.hidden = false;   // without JavaScript the button stays hidden and the page works as before
menu.addEventListener('click', () => setMenu(!isOpen()));
toc.addEventListener('click', e => { if (e.target.closest('a')) setMenu(false); });
document.addEventListener('click', e => { if (isOpen() && !toc.contains(e.target) && !menu.contains(e.target)) setMenu(false); });
document.addEventListener('keydown', e => { if (e.key === 'Escape' && isOpen()) { setMenu(false); menu.focus(); } });
matchMedia('(min-width: 76rem)').addEventListener('change', e => { if (e.matches) setMenu(false); });
// the contents mark the section being read: the last heading that has passed the upper fifth of the screen
const heads = [...document.querySelectorAll('article h2[id]')], links = new Map([...toc.querySelectorAll('a')].filter(a => a.hash).map(a => [a.hash.slice(1), a]));
let current = null, queued = false;
function mark() {
  queued = false;
  const h = heads.filter(h => h.getBoundingClientRect().top < innerHeight / 5).pop(), a = h ? links.get(h.id) : null;
  if (a === current) return;
  current?.removeAttribute('aria-current'); a?.setAttribute('aria-current', 'location'); current = a;
}
addEventListener('scroll', () => { if (!queued) { queued = true; requestAnimationFrame(mark); } }, { passive: true });
mark();
</script>"""

def social(title, description, path, ld_type):
    """Link previews in social media and chats: the same image as the start page (paper/ogshot.py), this page's title and line."""
    e = _h.escape
    return "\n".join([
        f'<meta property="og:type" content="{"article" if ld_type == "TechArticle" else "website"}">',
        f'<meta property="og:url" content="{SITE}{path}">',
        f'<meta property="og:site_name" content="{PUBLIC_NAME} OS">',
        f'<meta property="og:title" content="{e(title)}">',
        *([f'<meta property="og:description" content="{e(description)}">'] if description else []),
        f'<meta property="og:image" content="{SITE}/assets/og.png">',
        '<meta property="og:image:width" content="2400">',
        '<meta property="og:image:height" content="1260">',
        f'<meta property="og:image:alt" content="{PUBLIC_NAME} OS: Bare minimum. Verified. Real-time. An OS for the AI era.">',
        '<meta name="twitter:card" content="summary_large_image">'])

def jsonld(title, description, path, ld_type, modified, in_wiki):
    """Structured data for search engines and assistants (schema.org), without personal names: the page, where it sits, its licence,
    date and publisher."""
    url = SITE + path
    crumbs = [("Silent Zero OS", SITE + "/")] + ([("Wiki", SITE + "/wiki/")] if in_wiki and path != "/wiki/" else []) + [(title.split(" · ")[0], url)]
    node = {"@type": ld_type, "@id": url + "#page", "url": url, ("headline" if ld_type == "TechArticle" else "name"): title.split(" · ")[0],
            "inLanguage": "en", "isPartOf": {"@id": SITE + "/#site"}, "license": "https://creativecommons.org/licenses/by/4.0/",
            "breadcrumb": {"@id": url + "#crumbs"}}
    if description:
        node["description"] = description[0].upper() + description[1:]
    if modified:
        node["dateModified"] = modified
    if ld_type == "TechArticle":
        node["author"] = node["publisher"] = {"@id": PUBLISHER["@id"]}
    trail = {"@type": "BreadcrumbList", "@id": url + "#crumbs",
             "itemListElement": [{"@type": "ListItem", "position": i + 1, "name": n, "item": u} for i, (n, u) in enumerate(crumbs)]}
    site = {"@type": "WebSite", "@id": SITE + "/#site", "url": SITE + "/", "name": PUBLIC_NAME + " OS", "inLanguage": "en",
            "publisher": {"@id": PUBLISHER["@id"]}}
    data = {"@context": "https://schema.org", "@graph": [node, trail, site, PUBLISHER]}
    return '<script type="application/ld+json">' + json.dumps(data, ensure_ascii=False).replace("</", "<\\/") + "</script>"

def page(title, head, body, crumb, path="/", description="", markdown=True, full_title=None, in_wiki=True, modified=None, ld_type="WebPage", noindex=False):
    back = '<li><a href="/">\u2190 The paper</a></li>' + ('' if title == "Wiki" or not in_wiki else '<li><a href="/wiki/">\u2190 Wiki index</a></li>')
    with_az = in_wiki and title != "Lexicon"   # the lexicon page has its letters at the top
    if with_az:
        back += '<li><a href="/lexicon/">A to Z: Lexicon</a></li>'
    toc = f'<li class="toc-search">{search.BUTTON}</li>' + back.replace('<li>', '<li class="toc-back">') + '<li><a href="#top">↑ Top</a></li>' + "".join(
        f'<li><a href="#{i}">{re.sub("<[^>]+>", "", t)}</a></li>' for i, t in re.findall(r'<h2 id="([^"]+)">(.*?)</h2>', body))
    shown = full_title if full_title else (PUBLIC_NAME + " wiki" if title == "Wiki" else title + " · " + PUBLIC_NAME + " wiki")
    return f"""<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1, viewport-fit=cover">
<title>{_h.escape(full_title) if full_title else (PUBLIC_NAME + " wiki" if title == "Wiki" else _h.escape(title) + " · " + PUBLIC_NAME + " wiki")}</title>
{('<meta name="description" content="' + _h.escape(description) + '">') if description else ""}
<link rel="canonical" href="{SITE}{path}">
{'<meta name="robots" content="noindex">' if noindex else ""}
{social(shown, description, path, ld_type)}
{'' if noindex else jsonld(shown, description, path, ld_type, modified, in_wiki)}
{('<link rel="alternate" type="text/markdown" href="' + md_url(path) + '">') if markdown else ""}
<link rel="icon" href="/favicon.ico?v={iv}" sizes="32x32">
<link rel="icon" href="/assets/favicon.svg?v={iv}" type="image/svg+xml">
<link rel="apple-touch-icon" href="/assets/apple-touch-icon.png?v={iv}">
<style>
{css}
</style>
</head>
<body>
<header class="hero slim" id="top">
  <div class="hero-inner">
    <p class="crumbs">{crumb}</p>
{head}
  </div>
</header>
<button class="menu" type="button" aria-controls="toc" aria-expanded="false" aria-label="Contents" hidden><span></span></button>
<div class="layout">
  <nav class="toc" id="toc" aria-label="Contents"><p>Contents</p><ol>{toc}</ol></nav>
  <article>
{body}
  </article>
</div>
{AZ_BAND if with_az else ""}
<footer><div><span class="about"><span>{PUBLIC_NAME} OS</span><span class="sep"> · </span><span>{"Wiki" if in_wiki else _h.escape(title)}</span><span class="sep"> · </span><span>Text <a href="https://creativecommons.org/licenses/by/4.0/">CC BY 4.0</a></span></span><span class="links"><a href="/">Paper</a> <a href="{REPO}/tree/main/wiki">GitHub</a> <a href="https://unwritten.studio/impressum">Imprint</a></span></div></footer>
{SCRIPT}
{search.OPENER}
</body>
</html>
"""

CRUMB = f'<a href="/">{PUBLIC_NAME} OS</a> · <a href="/wiki/">Wiki</a>'
def bits_plain(meta, p):
    """The meta line of a page as plain text: kind, status, date, number of sources."""
    kind = "Design" if meta["type"] == "design" else GROUP_NAME[meta["type"]][:-1]
    out = [kind] + ([p["by"]] if p["by"] else []) + [STATUS.get(meta.get("status", "drafted"), meta.get("status", "drafted"))]
    if meta.get("updated"):
        out.append("updated " + meta["updated"])
    if meta["type"] != "source" and p["n_sources"]:
        out.append(f'{p["n_sources"]} source{"s" if p["n_sources"] != 1 else ""}')
    return out
catalogue = []
written = 0
for name, p in pages.items():
    if name == "index":
        continue
    meta = p["meta"]
    body = re.sub(r"^# .+\n", "", p["body"], count=1, flags=re.M)
    html_body = to_html(wikilinks(body, name))
    # two blocks at the end: what the page rests on, and every other page it is connected with, either way
    order = lambda n: ([k for k, *_ in GROUPS].index(pages[n]["meta"]["type"]), pages[n]["title"].lower())
    def item(n, kind=True):
        by = f' <span class="kind">{_h.escape(pages[n]["by"])}</span>' if pages[n]["by"] else ""
        kd = f' <span class="kind">{GROUP_NAME[pages[n]["meta"]["type"]][:-1] if pages[n]["meta"]["type"] != "design" else "Design"}</span>' if kind else ""
        return f'<li><a href="{pages[n]["url"]}">{_h.escape(public(pages[n]["title"]))}</a>{by if not kind else kd}</li>'
    rests = [s for s in p["srcs"] if s in pages and s != name]
    if rests:
        html_body += ('\n<h2 id="page-sources">Sources</h2>\n<p class="links-note">What this page rests on.</p>\n<ul class="linked-from">'
                      + "".join(item(s, kind=False) for s in sorted(rests, key=order)) + "</ul>")
    related = sorted((links_out[name] | linked_from[name]) - set(rests) - {name}, key=order)
    if related:
        html_body += ('\n<h2 id="related-pages">Related pages</h2>\n<p class="links-note">Pages this one links to, and pages that link here.</p>\n<ul class="linked-from">'
                      + "".join(item(r) for r in related) + "</ul>")
    status = meta.get("status", "drafted")
    bits = [GROUP_NAME[meta["type"]][:-1] if meta["type"] != "design" else "Design"]
    if p["by"]:
        bits.append(_h.escape(p["by"]))
    bits.append(f'<a href="/wiki/#how">{STATUS.get(status, status)}</a>')
    if meta.get("updated"):
        bits.append(f'updated {date(meta["updated"])}')
    if meta["type"] != "source" and p["n_sources"]:
        bits.append(f'{p["n_sources"]} source{"s" if p["n_sources"] != 1 else ""}')
    sub = desc.get(name, "")
    sub = to_html(wikilinks(sub, "index")).strip().removeprefix("<p>").removesuffix("</p>") if sub else ""
    head = (f'    <div class="titleblock">\n      <h1 class="name">{_h.escape(public(p["title"]))}</h1>\n'
            + (f'      <p class="sub">{sub}</p>\n' if sub else "")
            + f'      <p class="ver">{" · ".join(bits)}</p>\n    </div>')
    out = p["file"].with_suffix(".html")
    plain = re.sub(r"\s+", " ", re.sub("<[^>]+>", "", _h.unescape(public(sub)))).strip()   # the one-line subtitle, for search results
    out.write_text(page(public(p["title"]), head, html_body, CRUMB, path=p["url"], description=plain, modified=meta.get("updated"), ld_type="TechArticle"), encoding="utf-8")
    # the same page as clean Markdown for assistants and agents: public name, links to the other pages' Markdown (llmstxt.org)
    md = [f"# {public(p['title'])}", ""]
    if plain:
        md += [f"> {plain[0].upper() + plain[1:]}", ""]
    md += [" · ".join([*bits_plain(meta, p), SITE + p["url"]]), "", public(wikilinks(body, name, markdown=True)).strip(), ""]
    for h, group in (("Sources", sorted(rests, key=order)), ("Related pages", related)):
        if group:
            md += [f"## {h}", ""] + [f"- [{public(pages[n]['title'])}]({SITE + md_url(pages[n]['url'])})" for n in group] + [""]
    out.with_suffix(".html.md").write_text("\n".join(md), encoding="utf-8")
    catalogue.append((name, p, plain))
    written += 1

# the wiki's front page: what it is, how it is made, then the catalogue
cat = re.sub(r"^# .+\n+(?:The catalogue.*\n+)?", "", index_md, count=1, flags=re.M)
cat = re.sub(r"^## zOS$", "## Design", cat, flags=re.M)
nyc = re.search(r"^## Not yet covered\n.*?(?=^## |\Z)", cat, flags=re.M | re.S)
if nyc:   # it has no links, so it closes the catalogue instead of interrupting it
    cat = cat[:nyc.start()] + cat[nyc.end():].rstrip() + "\n\n" + nyc.group(0)
def sort_section(md, heading, key):
    """Sorts the one-line entries under a heading: systems and concepts by name, sources by year."""
    m = re.search(rf"^## {heading}\n(.*?)(?=^## |\Z)", md, flags=re.M | re.S)
    if not m:
        return md
    lines = m.group(1).split("\n")
    items = [l for l in lines if l.startswith("- [[")]
    first = next(i for i, l in enumerate(lines) if l.startswith("- [["))
    rest = [l for l in lines[first:] if not l.startswith("- [[")]
    name = lambda l: re.match(r"- \[\[([^\]|]+)", l).group(1)
    block = "\n".join(lines[:first] + sorted(items, key=lambda l: key(name(l))) + rest)
    return md[:m.start(1)] + block + md[m.end(1):]
by_title = lambda n: re.sub(r"[^a-z0-9]", "", public(pages[n]["title"]).lower()) if n in pages else n
cat = sort_section(cat, "Systems", by_title)
cat = sort_section(cat, "Concepts", by_title)
cat = sort_section(cat, "Sources", lambda n: (n.startswith("nd-"), n))   # by year, then author; undated last
counts = {k: sum(1 for p in pages.values() if p["meta"].get("type") == k) for k, *_ in GROUPS}
intro = (f"This wiki gathers what the sources behind the paper show. It has a page for each source, each concept, each "
         f"system the paper builds on and each part of the design: {counts['source']} sources, {counts['concept']} concepts, "
         f"{counts['system']} systems and {counts['design']} parts of the design so far. Every page says what is proven, "
         f"tested or assumed, and on which source that rests.\n\n"
         f"## How this wiki is made {{#how}}\n\n"
         f"A language model writes the wiki and keeps it up to date from the sources in the project's research pool, after Andrej "
         f"Karpathy's idea of a wiki that a language model maintains. A daily run adds new sources and works older ones in.\n\n"
         f"- **Draft.** Written, not yet reviewed, or held back for a stated reason.\n"
         f"- **LLM reviewed.** A second, independent pass found every figure and every quotation in its source and read "
         f"the page's claims against the sources. This is the state of most pages.\n"
         f"- **Human curated.** Someone on the team has also compared the page with its sources.\n\n"
         f"A page can still be wrong or misleading in detail. If you find a mistake, please [open an issue]({REPO}/issues). "
         f"Wiki rules are noted [here]({REPO}/blob/main/wiki/CLAUDE.md), changes are followed [here]({REPO}/tree/main/wiki/log) and, up to 28 December 2026, [here]({REPO}/blob/main/wiki/log.md).\n\n")
index_body = ('<p class="az-lead">Looking for a term? The <a href="/lexicon/">lexicon</a> has every concept, system and '
              'part of the design in one line, A to Z, with a link to its page. Below, systems and concepts are listed by name '
              'and sources by year.</p>\n' + search.BUTTON + lexicon.az_bar(lx, "/lexicon/") + "\n" + to_html(intro + wikilinks(cat, "index")))
index_head = (f'    <div class="titleblock">\n      <h1 class="name">Wiki</h1>\n'
              f'      <p class="sub">What the sources behind the paper show, page by page.</p>\n'
              f'      <p class="ver">{len(pages) - 1} pages · updated {date(pages["index"]["meta"].get("updated", "2026-01-01"))} · <a href="#how">How this wiki is made</a></p>\n    </div>')
WIKI_DESC = "What the sources behind the Silent Zero paper show, page by page: designs, concepts, systems and sources, each with what is proven, tested or assumed."
(wiki / "index.html").write_text(page("Wiki", index_head, index_body, f'<a href="/">{PUBLIC_NAME} OS</a>', path="/wiki/", description=WIKI_DESC, modified=pages["index"]["meta"].get("updated"), ld_type="CollectionPage"), encoding="utf-8")
(wiki / "index.html.md").write_text(f"# Silent Zero wiki\n\n> {WIKI_DESC}\n\n" + re.sub(r" \{#[\w-]+\}$", "", public(wikilinks(intro + cat, "index", markdown=True)), flags=re.M).strip() + "\n", encoding="utf-8")
print(f"wiki: {written + 1} pages")

# what a script can find wrong with the wiki (wiki_lint.py); the reading half is the weekly run's
for msg in wiki_lint.check(root):
    print("wiki lint:", msg, file=sys.stderr)

# the lexicon: one line per term, collected from glossary and wiki (lexicon.py); G and W lead to the longer texts
for msg in lx_problems:
    print("lexicon:", msg, file=sys.stderr)
lx_body = ['<div class="wide">', search.BUTTON, lexicon.az_bar(lx, ""), ""]
for c in sorted({lexicon.letter(e) for e in lx}):
    lx_body.append(f'<h2 class="lx-letter" id="{c.lower()}">{c}</h2>\n<dl class="lexicon">')
    for e in (e for e in lx if lexicon.letter(e) == c):
        if e.get("see"):   # an abbreviation points to its full term
            lx_body.append(f'<div id="{e["id"]}"><dt>{_h.escape(public(e["term"]))}</dt><dd>see <a href="#{e["see_id"]}">{_h.escape(public(e["see"]))}</a></dd></div>')
            continue
        refs = []
        if e["glossary"]:
            refs.append(f'<a href="/#{e["glossary"]}" aria-label="{_h.escape(e["term"])} in the glossary">G</a>')
        if e["wiki"]:
            refs.append(f'<a href="{e["wiki"]}" aria-label="{_h.escape(e["term"])} in the wiki">W</a>')
        head_words, _, last = _h.escape(public(e["short"])).rpartition(" ")   # the references stay with the last word
        lx_body.append(f'<div id="{e["id"]}"><dt>{_h.escape(public(e["term"]))}</dt><dd>{head_words} <span class="nw">{last}<sup class="refs">{"".join(refs)}</sup></span></dd></div>')
    lx_body.append("</dl>")
lx_body.append("</div>")
lx_head = (f'    <div class="titleblock">\n      <h1 class="name">Lexicon</h1>\n'
           f'      <p class="sub">Every term in one line. G leads to the glossary, W to the wiki.</p>\n    </div>')
(root / "lexicon").mkdir(exist_ok=True)
(root / "lexicon" / "index.html").write_text(page("Lexicon", lx_head, "\n".join(lx_body), f'<a href="/">{PUBLIC_NAME} OS</a>', path="/lexicon/", description="Every term of the Silent Zero paper and wiki in one line.", markdown=False, ld_type="DefinedTermSet"), encoding="utf-8")

# --- the two doors, Use and Devel: real pages, also laid over the start page as sheets (paper/sheets.py, sheets.json) ---
for _n in sheets.NAMES:
    _d = sheets.DATA[_n]
    (root / _d["dir"]).mkdir(exist_ok=True)
    (root / _d["dir"] / "index.html").write_text(page(_d["title"], sheets.head(_n), sheets.article(_n), f'<a href="/">{PUBLIC_NAME} OS</a>',
        path=f"/{_d['dir']}/", description=_d["description"], full_title=f"{_d['title']} · {PUBLIC_NAME} OS", in_wiki=False), encoding="utf-8")
    (root / _d["dir"] / "index.html.md").write_text(sheets.markdown(_n), encoding="utf-8")

# --- what assistants and search engines read: sitemap.xml and llms.txt (the format: https://llmstxt.org/) ---
version = changelog.current(changelog.parse())
todate = version[:10]

def last_commit(*paths):
    """The date of the last commit that touched these sources, as YYYY-MM-DD; None without git history, and the entry then has no lastmod.
    The workflow Build page checks out the full history (fetch-depth: 0), so the date is the same there as in a local clone."""
    out = subprocess.run(["git", "-C", str(Path(__file__).resolve().parent.parent), "log", "-1", "--format=%cs", "--", *paths], capture_output=True, text=True)
    return (out.stdout.strip() or None) if out.returncode == 0 else None

# the lexicon is collected from the glossary and the wiki's pages (lexicon.py), each door from sheets.json (sheets.py);
# the PDF is the newest paper version, so its date is that version's
urls = [("/", todate), ("/silent-zero.pdf", todate), ("/wiki/", pages["index"]["meta"].get("updated", todate)),
        ("/lexicon/", last_commit("paper/glossary.md", "paper/lexicon.py", ":(glob)wiki/*/*.md", ":(exclude,glob)wiki/log/*.md"))]
urls += [(f"/{sheets.DATA[n]['dir']}/", last_commit("paper/sheets.json", "paper/sheets.py")) for n in sheets.NAMES]
urls += [(p["url"], p["meta"].get("updated")) for _, p, _ in catalogue]
sm = ['<?xml version="1.0" encoding="UTF-8"?>', '<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">']
for u, mod in urls:
    sm.append(f"  <url><loc>{SITE}{u}</loc>" + (f"<lastmod>{mod}</lastmod>" if mod else "") + "</url>")
(root / "sitemap.xml").write_text("\n".join(sm + ["</urlset>", ""]), encoding="utf-8")

ll = [f"# {PUBLIC_NAME} OS", "",
      "> Bare minimum. Verified. Real-time. An OS for the AI era. A working paper: a bootloader, a formally verified microkernel "
      "and the bare minimum to run AI agents safely and in real time, built entirely from existing open source.", "",
      f"This is a design, not a release: the paper makes the argument and says what is proven, tested or assumed. Text and figures are "
      f"CC BY 4.0, code is BSD-2-Clause. The wiki is written by a language model from the project's sources; every page states its "
      f"review status. Each wiki page has a clean Markdown version at its address plus `.md` (`page.html` is `page.html.md`).", "",
      "## Paper", "",
      f"- [{PUBLIC_NAME} OS, working paper ({'v' + version.split('-v')[-1]})]({SITE}/silent-zero.pdf): the full paper as PDF, always the newest version",
      f"- [The paper as a web page]({SITE}/): the same argument with a short summary first, in English (header also in German, French, Spanish, Italian)",
      f"- [The paper as Markdown]({SITE}/index.html.md): the source text of the newest version, with its references",
      f"- [Everything in one file]({SITE}/llms-full.txt): the paper, the two doors and every wiki page as one Markdown text", "",
      "## Start here", "",
      *[f"- [{sheets.DATA[n]['title']}]({SITE}/{sheets.DATA[n]['dir']}/index.html.md): {sheets.DATA[n]['description']}" for n in sheets.NAMES], "",
      "## Wiki", "",
      f"- [Wiki index]({SITE + md_url('/wiki/')}): how the wiki is made, and the catalogue of all pages"]
for key, title, blurb in GROUPS:
    if key == "source":
        continue
    ll += ["", f"## {title}", ""]
    ll += [f"- [{public(p['title'])}]({SITE + md_url(p['url'])})" + (f": {d}" if d else "")
           for _, p, d in sorted(catalogue, key=lambda t: t[1]["title"].lower()) if p["meta"]["type"] == key]
ll += ["", "## Project", "",
       f"- [Repository]({REPO}): code, paper source, wiki source",
       f"- [CONTRIBUTING.md]({REPO}/blob/main/CONTRIBUTING.md): how the team works and how to take part",
       f"- [Changes]({SITE}/#changes): where things stand, newest first", "",
       "## Optional", "",
       f"- [Lexicon]({SITE}/lexicon/): every term of the paper and wiki in one line"]
ll += [f"- [{public(p['title'])}]({SITE + md_url(p['url'])})" + (f" ({p['by']})" if p["by"] else "")
       for _, p, _ in sorted(catalogue, key=lambda t: t[1]["title"].lower()) if p["meta"]["type"] == "source"]
(root / "llms.txt").write_text("\n".join(ll) + "\n", encoding="utf-8")

# the paper as Markdown beside the start page, and llms-full.txt: the paper, the doors and every wiki page in one text
paper_md = (root / "paper" / "src.md").read_text(encoding="utf-8")
(root / "index.html.md").write_text(paper_md, encoding="utf-8")
full = [f"# {PUBLIC_NAME} OS: everything in one file", "",
        f"> The working paper ({version}), the two doors and every page of the wiki, as Markdown. Generated from the repository {REPO}; "
        "text CC BY 4.0. Each part starts with a line that gives its address.", ""]
full += ["---", "", f"Source: {SITE}/", "", paper_md.strip(), ""]
for n in sheets.NAMES:
    full += ["---", "", f"Source: {SITE}/{sheets.DATA[n]['dir']}/", "", (root / sheets.DATA[n]["dir"] / "index.html.md").read_text(encoding="utf-8").strip(), ""]
for u in ["/wiki/"] + [p["url"] for _, p, _ in sorted(catalogue, key=lambda t: ([k for k, *_ in GROUPS].index(t[1]["meta"]["type"]), t[1]["title"].lower()))]:
    f = root / md_url(u).lstrip("/")
    if f.exists():
        full += ["---", "", f"Source: {SITE}{u}", "", f.read_text(encoding="utf-8").strip(), ""]
(root / "llms-full.txt").write_text("\n".join(full) + "\n", encoding="utf-8")

# a page for addresses that do not exist (GitHub Pages serves 404.html): the start page's header, with a way back
nf_links = " · ".join([f'<a href="/wiki/">Wiki</a>', f'<a href="/lexicon/">Lexicon</a>']
                      + [f'<a href="/{sheets.DATA[n]["dir"]}/">{_h.escape(sheets.DATA[n]["tab"])}</a>' for n in sheets.NAMES])
(root / "404.html").write_text(f"""<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1, viewport-fit=cover">
<title>Nothing here · {PUBLIC_NAME} OS</title>
<meta name="robots" content="noindex">
<link rel="icon" href="/favicon.ico?v={iv}" sizes="32x32">
<link rel="icon" href="/assets/favicon.svg?v={iv}" type="image/svg+xml">
<link rel="apple-touch-icon" href="/assets/apple-touch-icon.png?v={iv}">
<style>
{css}
</style>
</head>
<body>
<header class="hero nf" id="top">
  <div class="hero-inner">
    <h1>Nothing here</h1>
    <p class="lede">This page is not part of the bare minimum.</p>
    <div class="titleblock">
      <p class="name">{PUBLIC_NAME} OS</p>
      <p class="sub">Bare minimum. Verified. Real-time. An OS for the AI era.</p>
    </div>
    <p class="status">The address may have moved, or it never existed. Everything else is one step away.</p>
    <div class="actions">
      <a class="btn go" href="/">Back to the paper</a>
      <span class="meta">{nf_links}</span>
    </div>
  </div>
</header>
<footer><div><span class="about"><span>{PUBLIC_NAME} OS</span><span class="sep"> · </span><span>Text <a href="https://creativecommons.org/licenses/by/4.0/">CC BY 4.0</a></span></span><span class="links"><a href="/">Paper</a> <a href="/wiki/">Wiki</a> <a href="{REPO}">GitHub</a> <a href="https://unwritten.studio/impressum">Imprint</a></span></div></footer>
</body>
</html>
""", encoding="utf-8")
# the search over all of it (search.py), from the pages just written
search.build(root, [(p["url"], GROUP_NAME[p["meta"]["type"]].removesuffix("s"), public(p["title"]), d, p["by"]) for _, p, d in catalogue], lx,
             [(f"/{sheets.DATA[n]['dir']}/", sheets.DATA[n]["title"], sheets.DATA[n]["description"]) for n in sheets.NAMES])
print(f"agents: sitemap.xml ({len(urls)} urls), llms.txt, llms-full.txt, 404.html, {len(catalogue) + 1} Markdown pages")
