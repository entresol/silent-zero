#!/bin/sh
# SPDX-License-Identifier: BSD-2-Clause
# Builds the site into _site/: the repository's own files, the paper's PDF, the landing page and the wiki.
# A new paper version also gets its PDF in versions/, to be committed with it. Nothing else in the repository changes.
# Needs Git, Python 3, Poppler, pandoc and pdfLaTeX (TeX Live with charter, helvet, microtype, titlesec, fancyhdr, xurl, booktabs).
set -eu
here=$(cd "$(dirname "$0")" && pwd)
root=$(cd "$here/.." && pwd)
work=$(mktemp -d)
trap 'rm -rf "$work"' EXIT
committed=$(git -C "$root" ls-files -ci --exclude-from="$root/.gitignore")
if [ -n "$committed" ]; then
  echo "error: generated files are committed; take them out with git rm --cached:" >&2
  echo "$committed" >&2
  exit 1
fi
site="$work/site"
mkdir "$site"
# every file of the repository that is not ignored, as it is: the page links into loader/, slice/ and versions/
(cd "$root" && git ls-files -co --exclude-standard -z | python3 -I -c '
import os, shutil, sys
for f in filter(None, sys.stdin.buffer.read().decode().split("\0")):
    if os.path.isfile(f):   # a file deleted but not yet committed is still listed
        to = os.path.join(sys.argv[1], f)
        os.makedirs(os.path.dirname(to), exist_ok=True)
        shutil.copy2(f, to)
' "$site")
cp "$here/src.md" "$here/figs/fig1.png" "$here/figs/fig2.png" "$here/figs/stations.json" "$work/"
python3 -I "$here/build_paper.py" "$work" >/dev/null
for pass in 1 2; do
  (cd "$work" && pdflatex -interaction=nonstopmode -halt-on-error paper.tex >/dev/null)
done
python3 -I "$here/build_site.py" "$work" "$site" >/dev/null
python3 -I "$here/build_wiki.py" "$site" >/dev/null
rm -rf "$root/_site"
mv "$site" "$root/_site"
echo "paper: $(pdfinfo "$work/paper.pdf" | awk '/^Pages/ {print $2}') pages; site: _site/"
