# SPDX-License-Identifier: BSD-2-Clause
"""Reads the changelog for the build: the entries, and the current paper version.

Each new entry is a file of its own in ../changelog/, so two pull requests never write to the same place. The entries up
to 28 December 2026 are in ../CHANGELOG.md; an entry added there still counts."""
import re
from pathlib import Path

PATH = Path(__file__).resolve().parent.parent / "CHANGELOG.md"
SCOPES = ("Paper", "Site", "Project")


def _entries(path):
    found = []
    for block in re.split(r"(?:^|\n)## ", path.read_text(encoding="utf-8"))[1:]:
        head, _, text = block.partition("\n")
        m = re.fullmatch(r"(\d{4}-\d{2}-\d{2}(?:-v\d+\.\d+)?) · (\w+)", head.strip())
        assert m and m.group(2) in SCOPES and text.strip(), f"{path.name}: {head}"
        found.append((m.group(1), m.group(2), " ".join(text.split())))
    return found


def parse(path=PATH):
    """Returns [(version, scope, text), ...], newest first; a version without -vX.Y is a date only."""
    entries = []
    for f in sorted((Path(path).parent / "changelog").glob("*.md"), reverse=True):
        found = _entries(f)
        assert len(found) == 1 and f.name.startswith(found[0][0][:10] + "-"), f"changelog/{f.name}: one entry, and its date first in the name"
        entries += found
    entries += _entries(Path(path))
    return sorted(entries, key=lambda e: e[0][:10], reverse=True)   # a stable sort: within a day the order stays


def has_pdf(version):
    return "-v" in version


def current(entries):
    """The newest paper version: the one printed on the paper and offered as the PDF."""
    return max((v for v, _, _ in entries if has_pdf(v)), key=lambda v: [int(n) for n in v.split("-v")[1].split(".")])
