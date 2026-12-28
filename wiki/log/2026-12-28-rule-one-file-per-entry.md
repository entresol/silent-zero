## [2026-12-28] rule | one file per log entry

Two wiki pull requests always conflicted at the end of `log.md`. Each new entry is now a file in `log/`; the entries up to today stay in `log.md`. The list of sources in `index.md` is sorted by name, which the lint checks, and `index.md` no longer carries a date: the build takes the newest page's. No page changes in substance.
