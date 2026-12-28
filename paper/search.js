// SPDX-License-Identifier: BSD-2-Clause
// The site search. paper/search.py writes the index and copies this file to /search/; a page imports it when a reader opens
// the search. Everything runs in the browser: the query leaves the machine at no point.
const STOP = new Set(('a an and are as at be but by for from has have if in into is it its no not of on or so such than that the their then ' +
  'there these they this to was were which will with').split(' '));   // the same list as in paper/search.py
const KIND = { Glossary: 1.3, Design: 1.3, Concept: 1.2, System: 1.2, Paper: 1.1, 'Start here': 1, Source: 0.7 };
const SHOWN = 20;

const split = s => s.normalize('NFKD').replace(/\p{M}/gu, '').toLowerCase().match(/[a-z0-9]+/g) || [];
let pages = null, byKey = null, lines = null, failed = false, seq = 0;

// --- finding ---
function prepare(list) {
  pages = list.map(([key, url, kind, title, line, by, other, heads]) => ({ key, url, kind, title, line, by, other,
    names: [title, ...other.split(' · ')].filter(Boolean).map(n => split(n).join(' ')),
    title_: split(title + ' ' + other), line_: split(line + ' ' + by), heads: heads.map(([text, id]) => ({ text, id, words: split(text) })) }));
  byKey = new Map(pages.map(p => [p.key, p]));
}

function lowest(word) {   // the first line whose word is not before this one; the file is sorted by character code
  let a = 0, b = lines.length;
  while (a < b) { const m = (a + b) >> 1; if (lines[m].slice(0, lines[m].indexOf('\t')) < word) a = m + 1; else b = m; }
  return a;
}

function inText(term) {   // page -> how well its text matches: the word itself counts more than a word that starts with it
  const hits = new Map();
  if (!lines) return hits;
  for (let i = lowest(term); i < lines.length && lines[i].startsWith(term); i++) {
    const tab = lines[i].indexOf('\t'), exact = tab === term.length ? 1 : 0.4;
    for (let j = tab + 1; j < lines[i].length; j += 5) {
      const p = byKey.get(lines[i].slice(j, j + 4)), s = exact * (1 + Math.log2(+lines[i][j + 4]));
      if (p && s > (hits.get(p) || 0)) hits.set(p, s);
    }
  }
  return hits;
}

const best = (list, term) => list.reduce((m, w) => w === term ? 1 : w.startsWith(term) ? Math.max(m, 0.5) : m, 0);

function find(query) {
  const all = split(query), kept = all.filter(w => w.length > 1 && !STOP.has(w)), whole = all.join(' ');
  if (!kept.length) return null;
  const terms = kept.map(w => w.length > 3 && w.endsWith('s') && !w.endsWith('ss') ? w.slice(0, -1) : w);   // "leases" finds "lease"
  const text = terms.map(inText), rare = text.map(h => 1 + Math.log(pages.length / (1 + h.size)));
  const out = [];
  for (const p of pages) {
    let score = 0, head = null, headScore = 0;
    const missed = terms.some((t, i) => {
      const title = best(p.title_, t), line = best(p.line_, t), body = text[i].get(p) || 0;
      let h = 0;
      for (const x of p.heads) { const s = best(x.words, t); if (s > h) h = s; }
      score += rare[i] * (8 * title + 3 * h + 2 * line + body);
      return !(title || line || body || h);
    });
    if (missed) continue;
    if (p.names.includes(whole)) score += 60;
    else if (p.names.some(n => n.startsWith(whole))) score += 12;
    for (const x of p.heads) {   // a heading that holds every word gives the hit a second link, straight to the section
      const s = terms.reduce((sum, t) => sum && best(x.words, t) && sum + best(x.words, t), 1);
      if (s > headScore) { headScore = s; head = x; }
    }
    out.push({ p, head, score: score * (KIND[p.kind] || 1) });
  }
  return out.sort((a, b) => b.score - a.score || a.p.title.localeCompare(b.p.title));
}

// --- the dialog ---
const el = (tag, props = {}, ...kids) => { const e = Object.assign(document.createElement(tag), props); e.append(...kids); return e; };
const style = el('link', { rel: 'stylesheet', href: '/search/search.css' });
const input = el('input', { type: 'search', id: 'sr-q', autocomplete: 'off', spellcheck: false, enterKeyHint: 'search', placeholder: 'Paper, wiki and lexicon' });
input.setAttribute('autocapitalize', 'off');
const status = el('p', { className: 'sr-status' }), list = el('ol', { className: 'sr-list' });
status.setAttribute('role', 'status');
const close = el('button', { type: 'button', className: 'sr-close', textContent: 'Close' });
const label = el('label', { htmlFor: 'sr-q' });   // the lens is the label a reader sees; its name is for screen readers
label.innerHTML = '<svg class="sr-lens" viewBox="0 0 20 20" width="1em" height="1em" fill="none" stroke="currentColor" stroke-width="1.6" stroke-linecap="round" aria-hidden="true"><circle cx="8.5" cy="8.5" r="5.75"/><path d="M12.8 12.8 17.5 17.5"/></svg><span>Search</span>';
const box = el('dialog', { className: 'sr' }, el('form', { className: 'sr-top' }, label, input, close), status, list);
box.setAttribute('aria-label', 'Search');

function hit({ p, head }) {
  const a = el('a', { href: p.url }, el('span', { className: 'sr-title', textContent: p.title }),
    el('span', { className: 'sr-kind', textContent: p.by ? `${p.kind} · ${p.by}` : p.kind }));
  const li = el('li', {}, a);
  if (p.line) li.append(el('p', { textContent: p.line }));
  if (head) li.append(el('p', { className: 'sr-sec' }, 'Section: ', el('a', { href: p.url.split('#')[0] + '#' + head.id, textContent: head.text })));
  return li;
}

function show() {
  const q = input.value;
  if (failed) { status.replaceChildren('The search could not be loaded. The ', el('a', { href: '/lexicon/', textContent: 'lexicon' }), ' lists every term.'); list.replaceChildren(); return; }
  if (!pages) { status.textContent = 'Loading …'; return; }
  const hits = find(q);
  list.replaceChildren(...(hits || []).slice(0, SHOWN).map(hit));
  if (!hits) status.textContent = q.trim() ? 'Type a longer or more specific word.' : '';
  else if (!hits.length) status.textContent = lines ? 'Nothing found.' : 'Loading …';
  else status.textContent = hits.length > SHOWN ? `The first ${SHOWN} of ${hits.length} results` : `${hits.length} result${hits.length > 1 ? 's' : ''}`;
}

async function load() {   // titles and headings first, so results appear before the larger word index is there
  failed = false;
  const get = f => fetch('/search/' + f).then(r => { if (!r.ok) throw new Error(r.status); return r; });
  try {
    const text = get('words.txt').then(r => r.text());
    text.catch(() => {});   // reported below, once
    prepare(await (await get('pages.json')).json());
    show();
    lines = (await text).trimEnd().split('\n');
  } catch (_) { failed = true; pages = lines = null; }
  show();
}

input.addEventListener('input', () => { const my = ++seq; setTimeout(() => { if (my === seq) show(); }, 60); });
box.querySelector('form').addEventListener('submit', e => {   // Enter opens the first result
  e.preventDefault(); seq++; show();
  if (lines) list.querySelector('a')?.click();
});
close.addEventListener('click', () => box.close());
box.addEventListener('click', e => { if (e.target === box || e.target.closest('a')) box.close(); });   // the empty margin, or a hit on this page
box.addEventListener('keydown', e => {
  if (e.key === 'Escape') { e.stopPropagation(); return; }   // closes this dialog only, not a sheet under it
  if (e.key !== 'ArrowDown' && e.key !== 'ArrowUp') return;
  const stops = [input, ...list.querySelectorAll('li > a')], at = stops.indexOf(document.activeElement);
  if (at < 0) return;
  e.preventDefault();
  stops[Math.min(Math.max(at + (e.key === 'ArrowDown' ? 1 : -1), 0), stops.length - 1)].focus();
});

let styled = null;
export async function open() {
  styled ??= new Promise(done => { style.onload = style.onerror = done; document.head.append(style); document.body.append(box); });
  await styled;
  if (!lines) load();
  if (!box.open) box.showModal();
  input.focus(); input.select();
}
