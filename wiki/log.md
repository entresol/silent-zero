# Log

**The newest entries are in [`log/`](log/), one file each. This file holds the entries up to 28 December 2026.**

What happened in the wiki, newest last. Find the last entries with `grep "^## \[" log.md | tail -5`.

## [2026-10-25] setup | schema, index, log

Schema in `CLAUDE.md`. The wiki starts empty; the first sources are worked in one at a time, with a person, to settle the page format.

## [2026-10-25] ingest | 2026-sillitoe-resurrecting-sel4-wcet

Together with `nd-trustworthy-wcet-worst-case`, which it updates. Created: both source pages, [[wcet-analysis]], [[sel4]], [[cva6]], [[kernel]]. Question raised: does Section 4's "only on open RISC-V" still hold now that Arm publishes in-order latencies again? Fact check by a second agent: about 115 claims, 13 too strong or unsupported, all fixed. Pool candidate: Blackham et al. 2011 (RTSS), to settle ARM11 versus Armv7. Schema: evidence kind `progress`, rules on hedges, marked inferences and front matter in the linter.

## [2026-10-28] setup | rings, daily ingest

`rings.md` orders the backlog of 86 pool sources in three rings: 20 load-bearing sources (one group per part of the design), 50 neighbours, rivals and attacks, 18 on history and setting. Ring 1 is open. The daily run now works in its own new sources and up to three from the backlog per day, each with a second agent's fact check. Ring 2 still has to be sorted before it opens.

## [2026-10-29] ingest | ring 1, kernel group

Six sources: 2009-klein-sel4-formal-verification, nd-sel4-verified-configurations, 2026-sel4-functional-correctness-proof, 2026-heiser-mcs-safety-os (slides only), 2026-trustworthy-guaranteeing-timeliness-mcs, 2018-klein-formally-verified-software (full text now in the pool). Created: six source pages, [[functional-correctness]], [[mixed-criticality]]. Rewritten: [[sel4]], [[kernel]]. Changed: [[wcet-analysis]], [[nd-trustworthy-wcet-worst-case]], [[2026-sillitoe-resurrecting-sel4-wcet]]. Questions: the paper's "only for the ARM11 processor" is narrower than three sources (Armv6 and Armv7); the verified-configurations page still calls MCS ongoing after the June 2026 announcement. Pool candidates: Lyons et al. 2018, Mi et al. 2019, Sewell et al. 2011, 2013, 2016, Murray et al. 2013. Fact check by Claude in the session against the texts; vorfeld.py did not run (spacy missing).

## [2026-10-29] ingest | ring 1, static system and drivers

Four sources: nd-sel4-microkit-user-manual, 2026-trustworthy-lionsos (introduction page), 2022-parker-sel4-device-driver (slides only), 2026-tyler-smt-based-deductive. Created: four source pages, [[microkit]], [[lionsos]], [[static-system]], [[drivers]]. Changed: [[sel4]], [[kernel]]. Questions: the paper's "nothing is loaded at run time" is stricter than LionsOS, which swaps components at run time; whether 2025-heiser-fast-secure-adaptable, cited by the paper for the driver VM, should move from ring 2 to ring 1. Pool candidates: Åman Pohjola et al. 2023, Ryzhyk et al. 2009, Murphy et al. 2025. Fact check by Claude in the session; vorfeld.py did not run.

## [2026-10-29] ingest | ring 1, safety path, real time, timing, root of trust

Five sources: 2022-wistoff-systematic-prevention-core, 2026-trustworthy-where-are-we (slides fetched from the programme page), 2025-nesti-use-simplex-architecture, 2025-black-real-time-execution, 2026-google-opentitan-shipping-production. 2001-sha-using-simplicity-control is blocked: only bibliographic data is open. Created: five source pages, [[time-protection]], [[simplex]], [[action-chunking]], [[opentitan]], [[safety-path]], [[real-time-loops]], [[root-of-trust]]. Changed: [[kernel]], [[cva6]]. No contradiction with the paper; the paper's Simplex claim rests on a source the wiki cannot read yet. Fact check by Claude in the session; vorfeld.py did not run.

## [2026-10-29] ingest | ring 1, broker

Four sources: 1988-hardy-confused-deputy-or, 2006-miller-robust-composition-towards (chapters 1–3, 8, 9, 12 only), 2025-debenedetti-defeating-prompt-injections (main text; appendices not read), 2026-nasr-attacker-moves-second (arXiv v1). Created: four source pages, [[confused-deputy]], [[object-capabilities]], [[prompt-injection]], [[broker]]. Question: the paper's Table 1 says CaMeL has "provable security"; the source's guarantee is by design with an unverified interpreter. Ring 1 is done except Sha 2001, which is blocked. Fact check by Claude in the session; vorfeld.py did not run.

## [2026-10-29] lint | independent review of ring 1

Two further readings first: Miller chapter 11 and CaMeL appendices D, E and I (revocation across machines; policy triggering rates). Then five reviewers with fresh context, four checking one group each against the source texts and the paper, one checking the wiki as a whole; about 95 findings. Fixed: claims stronger than their sources (MCS proof level, budgets as proven, OpenTitan as tested, driver proof without its trusted parts, chunking credited with what RTC does), facts missing from pages (Nasr et al. skip CaMeL by design; CaMeL names a ROP-like attack on itself; Nesti et al. date Simplex to 1994; Microkit's paths between components beyond channels; integrity not stated for MCS), misread paper passages ("into the core"; Section 4, not 3, for Simplex), unmarked inferences, citations, front matter, index counts, a broken link, and workflow wording on public pages. Rewritten: static-system, drivers, safety-path, real-time-loops, broker, microkit, lionsos, simplex, action-chunking, prompt-injection, confused-deputy, object-capabilities and six source pages. Questions moved from the pages to the pull request. Not changed: list items that start with a bold label and a full stop, used across all pages since the first ingest; a decision for the team. vorfeld.py still did not run.

## [2026-10-29] lint | vorfeld, and Sha 2001 out of ring 1

`vorfeld.py` now runs through `uv run` without installing spaCy; the schema says how. Run on all 42 pages: most hits came from semicolons and merged lists; ten sentences without a verb or with a long opening were rewritten. 2001-sha-using-simplicity-control moved from ring 1 to ring 3: the pattern goes back to 1994 and is history, not part of the bare minimum. Ring 1 is complete.

## [2026-10-30] ingest | firmware and boot, core (14 sources)

nd-coreboot-architecture, nd-coreboot-vboot, nd-coreboot-measured-boot, nd-chromeos-verified-boot, nd-tfa-firmware-design (cold boot and runtime services), nd-opensbi (README), nd-uboot-verified-boot, nd-raspberrypi-boot (boot chapters, from the documentation's source repository), nd-sel4-x64-platform, nd-caliptra (README), 2018-cook-model-checking-boot, 2020-straznickas-verified-first-stage, 2021-tao-dice-formally-verified, 2022-zhang-pa-boot-formally (main sections). Created: fourteen source pages, [[bootloader]], [[coreboot]], [[tf-a]], [[opensbi]], [[raspberry-pi]], [[verified-boot]], [[measured-boot]]. Rewritten: [[root-of-trust]]. Changed: [[opentitan]]. The firmware group is split into core and periphery; nd-openbios moved to ring 3. Question: the paper's loader has no fallback, where vboot and Chromium OS recover automatically.

## [2026-10-30] lint | independent review of the firmware core

Three reviewers with fresh context checked the fourteen firmware sources and the pages built on them; 63 findings. Fixed: vboot's recovery described as automatic (only the switch between signed slots is); Boot Guard and AMD HVB credited with the measurement root (they root verification); Straznickas presented as a verifying loader (it is a measurement root that signs); DICE presented as measurement only (it authenticates first); the paper said to leave open whether its loader verifies or measures (it does both); Caliptra's licence and releases; the Pi's bootloader replaceable from the SD card and its own A/B fallback; missing author limits for PA-Boot and DICE\*; hedges and scopes. Rewritten: [[bootloader]], [[root-of-trust]], three source pages.

## [2026-10-30] lint | review of all 63 pages

Every figure and every quotation on every page was searched in its source or in the paper; all were found. The pages on concepts, systems and the design were read in full against their sources, the source pages for their limits and for what a partial reading leaves out. No page is held back. All pages are now `reviewed`. One fix: the Microkit manual's "does not provides" is quoted with [sic].

## [2026-10-30] move | into the public repository

The wiki moved from `wiki-draft/` of the private research repository to `wiki/` of the public one. `zos/` is now `design/`, and the page type `zos` is `design`. The status levels are `drafted`, `reviewed` and `doublechecked`. The project's name is written `zOS` and replaced by the build. The rings are a guide to the order, no longer a gate.

## [2026-10-30] update | bootloader

Added the project's boot video (seL4 16.0.0 release kernel to user space on RISC-V in QEMU, through OpenSBI and seL4's ELF loader) to [[bootloader]], with the reading that it shows seL4's boot chain, not the zOS loader. seL4 16.0.0's general verified RISC-V configurations are set for this platform (`hifive`); whether the video's kernel was built in one of them is open. [[nd-sel4-verified-configurations]] now notes that the documentation page lists fewer RISC-V platforms than the configuration files.

## [2026-10-30] update | bootloader

The boot video now shows the official seL4 16.0.0 kernel built with the preset `RISCV64_MCS_verified`, rebuildable from `loader/sel4-demo/`. [[bootloader]] says so, and that the proofs cover the C code, not the binary, the emulated hardware or the boot chain before the kernel.

## [2026-10-31] ingest | 2026-anthropic-project-glasswing-securing, 2026-anthropic-project-glasswing-initial, 2026-bower-cohesix-research-operating

Daily run, backlog of ring 2. Created: three source pages, [[ai-vulnerability-discovery]], [[cohesix]]. Changed: [[broker]] (Related), [[raspberry-pi]]. Cohesix was read from its landing page only (`partial`). 2023-amar-cheriot-complete-memory was skipped: the pool holds no text for it, only a landing-page link.

## [2026-10-31] rule | the daily run merges its own wiki pull request

The team decided that the daily run's pages go live without waiting for a person, once every page is `reviewed`, no open question concerns a wiki page and the build has run. It merges with squash; `wiki/.cache/` is now ignored, after a run had committed extracted source texts.

## [2026-10-31] update | bootloader

[[bootloader]] lists the zOS loader in front of the official seL4 kernel on QEMU's HiFive model: good image to user space, one flipped bit stopped before seL4's ELF loader, with a video of both runs. The reading says what the hash check does not cover and gives the loader's current size.

## [2026-10-31] rule | source texts outside the repositories; when the build counts

The daily run extracts source texts to `/tmp/wiki-text/`, outside both repositories, instead of `wiki/.cache/text/`. The merge condition on the build now names the commit it can be met on: the build pushes the rendered HTML as a commit of its own, and no check runs on that one.

## [2026-10-31] rule | only wiki pages cross over

The build now fails a pull request in which any commit brings into `wiki/` something other than the pages, the index, the log, the rings, the schema and their HTML, a page without front matter, or a page over 20 KB. It checks every commit, not only the result, because a merge commit keeps what a later commit removed.

## [2026-10-31] ingest | 2011-waterman-risc-v-instruction, 2014-asanovic-instruction-sets-free, 2024-riscv-unprivileged-isa-manual, 2024-riscv-privileged-isa-manual, nd-riscv-international-about, nd-sifive-risc-v-history, nd-sifive-hifive-unleashed, 2024-sifive-hifive-premier-p550, nd-sel4-supported-platforms, 2026-sel4-release-17

RISC-V in the wiki, asked for by the team. Created: ten source pages, [[risc-v]], [[sifive-hifive]]. Changed: [[sel4]], [[kernel]], [[cva6]], [[opensbi]], [[bootloader]], [[nd-sel4-verified-configurations]], index. The specifications were read in part (introductions). seL4 17.0.0, released the day before, extends the C-level RISC-V proof to every supported board; MCS stays on `hifive`. Question raised: AArch64 confidentiality, listed by the documentation page, in progress by the release notes; [[kernel]] and [[sel4]] left unchanged on this point.

## [2026-10-31] rule | the lexicon

Every concept and system page joins the lexicon at `/lexicon/`: with `glossary:` when the paper's glossary has the term, otherwise with its own `short:` line. Added to all 25 concept and system pages.

## [2026-10-31] update | bootloader, 2026-sel4-release-17

The boot demo now builds seL4 17.0.0 (commit `62e345c`, with the seL4_tools and util_libs commits of the release manifest, unchanged from 16.0.0). Same preset files, kernel 58,428 bytes. Both videos re-recorded; [[bootloader]] and [[2026-sel4-release-17]] say so.

## [2026-10-31] ingest | 2023-amar-cheriot-complete-memory, 2025-cnx-nuvoton-introduces-first, 2025-costa-securing-ai-agents, 2025-darpa-ai-cyber-challenge

Ring 2, in a session. Created: four source pages, [[cheriot]], [[information-flow-control]]. Changed: [[object-capabilities]], [[opentitan]], [[prompt-injection]], [[broker]], [[ai-vulnerability-discovery]]. The CHERIoT paper was fetched from cheriot.org into the pool first. The paper's Table 1 row on agent authority gives CaMeL's figures; FIDES enforces information flow, not capabilities.

## [2026-10-31] ingest | 2022-google-announcing-kataos-sparrow, 2025-google-building-next-generation, 2023-greshake-not-what-you, 2026-he-neuro-symbolic-proof

Ring 2, in a session. Created: four source pages, [[kataos]], [[proof-automation]]. Changed: [[sel4]], [[opentitan]], [[broker]], [[confused-deputy]], [[prompt-injection]], [[real-time-loops]], [[safety-path]], [[action-chunking]]. He et al.'s 77.6 per cent covers three evaluation splits of FVEL; the OSDI version is a separate pool entry, still open.

## [2026-10-31] rule | every wiki pull request brings its changelog entry

A wiki pull request adds one entry `· Site` to `CHANGELOG.md`, listing sources, new and changed pages and new lexicon terms, so the changelog keeps pace with the wiki without a separate step. The merge conditions of the daily run now also cover a session working through the rings.

## [2026-11-01] ingest | 2025-heiser-fast-secure-adaptable, 2024-lattuada-verus-practical-foundation, 2026-hubbard-agentos-operating-system

Ring 2, daily run. Created: three source pages, [[agentos]], [[verus]]. Changed: [[lionsos]], [[drivers]], [[proof-automation]], [[cohesix]], index, rings. Notes for the paper, not decided here: Section 3 says legacy drivers "above all for graphics and AI accelerators" cite Heiser et al. 2025, whose driver VMs cover a framebuffer, Ethernet, SD and sound; Verus's "3 to 61 times" is the range of two list benchmarks. Candidate for the pool, not yet in it: Zhao et al. 2025, the verified NIC driver that Heiser et al. cite.

## [2026-11-02] ingest | 2019-markettos-thunderclap-exploring-vulnerabilities, 2026-moore-cheri-is-being, nd-sel4-sel4-roadmap

Rings 1 and 2, daily run. Created: three source pages, [[iommu]]. Changed: [[drivers]], [[root-of-trust]], [[kernel]], [[sel4]], [[cheriot]], [[2026-sel4-functional-correctness-proof]], index, rings. The roadmap confirms the paper's third quarter of 2027 for AArch64 (MCS, C level). Thunderclap confirms the paper's sentence with two qualifications, stated in [[drivers]]. Skipped, no text available: nd-linux-landlock-unprivileged-access, nd-linux-real-time-preemption (docs.kernel.org not reachable from the run). Held back for a decision: the ARSENAL talk page.

## [2026-11-02] rule | lint every week, open decisions as issues, a limit on the backlog

The lint now runs: its mechanical half as `paper/wiki_lint.py` in every build, its reading half in the daily run on Mondays. Each question under **Needs a decision** also becomes an issue labelled `needs-decision`, so it is not lost when its pull request is merged. With more than five such issues open, the daily run works in only the day's new sources and leaves `rings.md` alone. The first run of `wiki_lint.py` found nothing.

## [2026-11-03] ingest | 2026-microkit-release-2-4-0, 2026-zou-agentkernel-trust-native, 2026-ahn-promise-proof-automation

Sources added to the pool today, daily run. Created: three source pages. Changed: [[microkit]] (now 2.4.0), [[static-system]], [[proof-automation]], [[broker]], index, rings. Microkit 2.4.0 closes two authority leaks (reply capabilities, parent fault endpoint). AgentKernel and PROMISE were read in part, and the pages say which parts.

## [2026-11-03] ingest | nd-linux-landlock-unprivileged-access, nd-linux-real-time-preemption, 2024-trail-leftoverlocals-listening-llm

Ring 2, daily run. Created: three source pages, [[landlock]], [[preempt-rt]]. Changed: [[drivers]], [[real-time-loops]], index, rings. The two Linux pages were saved on 2 November and are now read; for PREEMPT_RT three subpages of the kernel documentation were also read and saved in the private repository, the other chapters were not. LeftoverLocals confirms the paper's sentence in Section 6 with the device and model named. Open for the paper, not the wiki: Section 2.3 says the first proof covered about 8,700 lines of C, and the project page says 7,500 of 8,700 lines were verified; the paper's sentence that new code in a memory-safe language "without rewriting the old, works" is stronger than the Android post. Skipped, held for a decision: the ARSENAL talk page (open issue).

## [2026-11-04] ingest | nd-trustworthy-proof-statistics, 2025-vander-rust-android-move, 2025-yang-autoverus-automated-proof

Ring 2, daily run. Created: three source pages, [[memory-safe-code]]. Changed: [[sel4]], [[kernel]], [[2009-klein-sel4-formal-verification]], [[proof-automation]], [[verus]], [[kataos]], [[landlock]], index, rings. The project page confirms the paper's 25 person-years and "under ten" for a repeat; the 2009 paper gives about 22 and 8, and the two differ in scope. The Android post confirms the paper's 20 per cent figure for 2025, with the qualifiers on its page. AutoVerus was read from its abstract page only, so its page stays `drafted`. Open for the paper, not the wiki: Section 2.3 says the first proof covered about 8,700 lines of C, and the project page says 7,500 of 8,700 lines were verified; the paper's sentence that new code in a memory-safe language "without rewriting the old, works" is stronger than the Android post. Skipped, held for a decision: the ARSENAL talk page (open issue).

## [2026-11-05] ingest | 2026-proofcraft-sel4-security-proofs, 2026-jiang-futurertc-real-time, 2026-shen-mcp-38-comprehensive

Sources added to the pool today, daily run; the backlog was held back because more than five decisions are open. Created: three source pages. Changed: [[sel4]], [[kernel]], [[broker]], [[real-time-loops]], [[prompt-injection]], [[action-chunking]], index, rings. The news item on AArch64 confidentiality was read on the seL4 news page; the Proofcraft announcement it links was not reachable from the research environment, and the assumptions page was not read. FutureRTC's real-robot numbers are not quoted because the text extraction garbled them.

## [2026-11-05] ingest | 2026-zhang-agent-libos-runtime, 2026-zhao-agenticos-intent-oriented, 2026-ke-quine-realizing-llm, 2026-narisetty-adaptive-evaluation-out, 2026-maloyan-breaking-protocol-security, 2026-huang-model-context-protocol, 2026-he-neuro-symbolic-proof-osdi, 2024-zhang-selene-pioneering-automated

Ring 2, worked in a session, eight sources. Created: eight source pages, [[model-context-protocol]], [[agent-operating-systems]]. Changed: [[broker]], [[prompt-injection]], [[information-flow-control]], [[object-capabilities]], [[proof-automation]], [[agentos]], [[2026-he-neuro-symbolic-proof]], index, rings. The paper's two sentences on AgenticOS and Agent libOS (Section 5) are confirmed, the second with the qualification that Agent libOS keeps authority from growing with the action surface and still allows deliberate later grants. The OSDI version of He et al. confirms the 77.6 and 20 per cent and gives 79.8 per cent for the effort saving where the preprint says 71.1; the paper does not use that figure. Noted for the paper, not decided here: the Maloyan and Namiot tables disagree on the isolation level behind AttestMCP's 8.7 per cent. Held back for decisions: ARSENAL (open issue).

## [2026-11-06] ingest | 2026-sharma-agent-operating-systems, 2026-rinard-testing-credible-compilation

Sources added to the pool today, daily run; the backlog was held back because more than five decisions are open. Created: two source pages. Changed: [[broker]], [[proof-automation]], index, rings. Both sources were read in part, and the pages say which parts. The agent-OS paper is another design above a conventional kernel with no implementation; the paper's Section 5 does not cite it. The Axon compiler is one author's report of proofs written by a coding agent, not about seL4.

## [2026-11-07] ingest | 2026-wu-mosaic-knowledge-guided

Source added to the pool today, daily run; the backlog was held back because more than five decisions are open. Created: one source page, read in part (the evaluation and discussion in full, the method in outline). Changed: [[broker]] (a table row, a related entry, the open question on sequences), [[prompt-injection]], index, rings. No question for the team: the source measures attacks on other systems' defences and contradicts no claim of the paper, whose sentence on enforcement at every tool call is addressed by the reading under 'For zOS' on the source page.

## [2026-11-09] ingest | 2026-sharma-agent-operating-system

Source added to the pool today, daily run; the backlog was held back because more than five decisions are open. Created: one source page, read in part; the page says which parts. Changed: [[broker]] (a row on the second AOS paper and its delegation rule), [[2026-rinard-testing-credible-compilation]], index, rings. The AOS-0001 paper extends the authors' earlier one and is again a design without implementation or proof. The day's second source, Trivet, was first written up here and again on 2026-11-13; when this branch was brought up to date with `main` the 2026-11-13 page and its fact check were kept. On 2026-11-19 the AOS-0001 page was set to `reviewed`: the second agent's fact check of 2026-11-09 had flagged eight points, all fixed, and the page makes no claim about the chapters not read, so the reason for holding it back (a page resting on the unread part of a source) did not apply. Set from that record; the paper itself was not read again.

## [2026-11-09] lint

`wiki_lint.py` found nothing. Reading pass over the index counts and unlinked subjects, not over every page. Fixed: two source counts in the index that disagreed with the front matter ([[memory-safe-code]], [[iommu]]); the [[iommu]] page is now linked from [[kernel]], [[static-system]], [[microkit]], [[raspberry-pi]] and [[sel4]], which named the subject without a link. Contradictions between pages and claims replaced by newer sources were not searched page by page; left open for a fuller pass.

## [2026-11-10] ingest | 2026-peters-gill-can-camels

Sources added to the pool today, daily run; the backlog was held back because more than five decisions are open. Created: one source page. Changed: [[broker]] (a table row, a related entry, an open question), [[prompt-injection]], index, rings. The CaMeL source shows by a constructed attack that CaMeL's guarantee does not carry over when agents call agents, and a protocol fix for trees of agents; the zOS paper does not discuss agents calling agents, so no question for the team. Trivet, the day's second source, was first written up here and again on 2026-11-13; when this branch was brought up to date with `main` the 2026-11-13 page and its fact check were kept. Candidates for the pool, named by the first source and not yet in it: Naik et al. (OMNI-Leak), Garby, Gordon and Sands (LLMbda calculus), Foerster et al. (CaMeL for computer-use agents). The second-agent fact check flagged nine points, all fixed; those on the CaMeL page were the zOS paper's agents in the plural, a formal ordering of two properties the authors leave open, an unmarked "static attacks" and figures needing their subset. The rest concerned the Trivet page that the 2026-11-13 page replaced.

## [2026-11-13] ingest | 2026-heiser-sel4-operating-systems, 2026-bansal-synergistic-simplex-cooperative, 2026-liao-llvm-translation-validation, 2026-liu-agentos-application-silos

Sources added to the pool today, daily run; the backlog was held back because more than five decisions are open. Created: four source pages. Changed: [[sel4]], [[kernel]], [[lionsos]], [[simplex]], [[safety-path]], [[proof-automation]], [[broker]], index, rings. Heiser's overview was read in full and gives a third count of C lines for the first proof (8,500), recorded on [[kernel]] and [[sel4]] and linked to the open question. The other three were read in part, and each page says which parts. No new question for the team.

## [2026-11-14] ingest | 2026-heiser-trustworthy-systems-update

Source added to the pool today, daily run; the backlog was held back because more than five decisions are open (eight). Created: one source page, read from the slides alone. Changed: [[wcet-analysis]] (the scaling fix and the build time, next to the July paper's three hours), [[kernel]], [[sel4]], [[microkit]], [[lionsos]], index. The slides state no proof status for multikernel seL4, so the plan of the roadmap stands. No question for the team.

## [2026-11-16] lint

Monday pass. `wiki_lint.py` found nothing. The reading half was partial: no page is `drafted` apart from today's two (so no held-back reason to re-examine), and the pages touched today were compared with their neighbours; a full read of all pages for contradictions was not done in this run. Found and fixed: nothing. Left open: the questions already open as issues.

## [2026-11-16] ingest | 2026-murphy-formalising-device-protocols, 2026-nguyen-booting-windows-x86-64

Sources added to the pool today, daily run; the backlog was held back because more than five decisions are open (eight). Created: two source pages, both read from the slides alone; the fact check by a second agent flagged about 20 claims (stronger wording, missing hedges, unmarked inferences, one wrong direction of an implication), all fixed, both pages `reviewed`. Changed: [[drivers]] (a row on device models from Verilog, a row on the x86-64 VM machinery, the open point on the device model), [[lionsos]], index, rings. Murphy's talk is the Verilog work that the verified-driver paper names as concurrent; no device is proved end to end on the slides. Nguyen's talk makes no isolation claim. No question for the team.

## [2026-11-19] ingest | 2026-li-toolfence-fine-grained, 2026-chinaei-causality-laundering-denial

Sources added to the pool today, daily run; the backlog was held back because more than five decisions are open (eight). Created: two source pages, both read in part (the appendices of ToolFence and the layered design of the monitor were not). Changed: [[broker]] (two table rows, two related entries, an open question on what a refusal discloses), [[prompt-injection]], [[information-flow-control]], index, rings. Neither source contradicts a claim of the paper; the paper does not say what the broker returns on a refusal, which the open question records. No question for the team.

## [2026-11-19] ingest | 2026-lide-arsenal-assured-robotics

Worked in a session after the team decided on #68 to include it with a note on the field. Created: one source page, read from the abstract only. Changed: [[kernel]] and [[sel4]], which now record that `CAVEATS.md` of 17.0.0 says AArch64 confidentiality is "in progress" while the news item and the configurations page say it is proven (#69; the wiki follows the latter two), index, rings. The paper's sentences citing the talk are confirmed.

## [2026-11-20] ingest | 2026-steinder-towards-agent-operating, 2026-agarwal-multi-link-safety, 2026-rinard-quantitative-comparison-credible

Sources added to the pool today, daily run. Created: three source pages, each read in full. Changed: [[agent-operating-systems]], [[broker]], [[safety-path]], [[real-time-loops]], [[proof-automation]], index. The IBM paper is a position paper without measurements. The safety-filter preprint is simulation and one edge platform; it does not meet the safety-path page's rule that the loop owns its sensors. The Rinard follow-up quantifies the effort gap between verified and checked compiler passes. No question for the team. Candidates for the pool named by the sources and not yet in it: Hyperkernel (Nelson et al., SOSP 2017), Sewell, Myreen and Klein on translation validation for seL4 (PLDI 2013), Alive2, AgentSpec, AC4A, OSCBF.

## [2026-11-20] ingest | 2025-li-osvbench-benchmarking-llms, 2025-tu-agentic-verification-software, 2025-zhao-verifying-device-drivers

Backlog, in the order of the rings; no decision is open, so the limit did not hold. Created: three source pages, each read in full. Changed: [[proof-automation]] (two bullets), [[drivers]] (a second source for the Pancake row, the unverified transpiler and the missing link between driver proof and compiler theorem), index, rings. The effort and overhead figures of the Pancake paper differ from those of the later SMT-based paper; the page records both. No question for the team.

## [2026-11-21] ingest | 2026-li-pace-provenance-aware

Sources added to the pool today, daily run. Created: one source page, read in full except the reference list (proofs read, not independently verified). Changed: [[broker]], [[prompt-injection]], [[information-flow-control]], [[model-context-protocol]], [[object-capabilities]], [[confused-deputy]], the pages of [[2026-nasr-attacker-moves-second]] and [[2026-narisetty-adaptive-evaluation-out]], index. No question for the team.

## [2026-11-21] ingest | 2026-nikolaou-camelot-camel-orchestrated

Sources added to the pool today, daily run. Created: one source page, read in full. Changed: [[broker]], [[prompt-injection]], [[information-flow-control]], [[proof-automation]], the page of [[2025-debenedetti-defeating-prompt-injections]], index. No question for the team.

## [2026-11-21] ingest | 2026-jager-context-dependent-runtime

Sources added to the pool today, daily run. Created: one source page, read in full. Changed: [[simplex]], [[safety-path]], [[real-time-loops]], the page of [[2025-nesti-use-simplex-architecture]], index. No question for the team.

## [2026-11-21] ingest | 2026-zheng-assuring-learning-enabled

Sources added to the pool today, daily run. Created: one source page, read in full; a position paper without results. Changed: [[simplex]], [[safety-path]], [[proof-automation]], index. No question for the team.

## [2026-11-21] ingest | 2026-sison-two-interfaces-sel4

Backlog, in the order of the rings; no decision is open, so the limit did not hold. Created: one source page, read in full (an extended abstract). Changed: [[time-protection]], [[functional-correctness]], [[sel4]], [[microkit]], [[kernel]], the page of [[2026-trustworthy-where-are-we]], index, rings. No question for the team.

## [2026-11-21] ingest | 2024-wistoff-fence-t-s

Backlog, in the order of the rings; no decision is open, so the limit did not hold. Created: one source page, read in full (slides). Changed: [[time-protection]], [[cva6]], [[risc-v]], [[kernel]], [[real-time-loops]], the page of [[2022-wistoff-systematic-prevention-core]], index, rings. No question for the team.

## [2026-11-21] ingest | 2026-lu-faster-rethinking-real

Backlog, in the order of the rings; no decision is open, so the limit did not hold. Created: one source page, read in part (appendix A, D.3, most of E.2, Table 5 and the references not read; no claim rests on them). Changed: [[real-time-loops]], [[action-chunking]], [[safety-path]], the page of [[2025-black-real-time-execution]], index, rings. No question for the team.

## [2026-11-21] ingest | 2026-nvidia-announces-halos-robotics, 2026-nvidia-inside-halos-robotics, 2026-qnx-nvidia-deepen-collaboration, nd-sysgo-robotics-humanoids, nd-sysgo-safety-certification, 2026-abi-research-rtos-robotics-ranking, nd-sel4-proofs-certification, 2024-dickson-limitations-formal-verification

Sources the team decided to take in: the certified safety stacks for robots that exist today, and the question of certification. Created: eight source pages (the Dickson essay read in part, the ABI release is a press release about a paid report; the others in full), the system pages [[nvidia-halos]], [[qnx]] and [[pikeos]], and the concept page [[safety-certification]]. Changed: [[safety-path]] (a row, a paragraph, an open point), [[mixed-criticality]] (a section on commercial systems), [[sel4]] (a section on certification), index, rings. The vendors' pages claim certification readiness, listed certificates and a split of AI and safety functions that matches the safety path; none claims a formal proof. The seL4 Foundation's page names no certificate. No source contradicts a claim of the wiki.

## [2026-11-21] ingest | nd-nvidia-openshell-overview, 2026-red-hat-beyond-container-boundaries, 2026-microsoft-windows-platform-security-agents, 2026-microsoft-execution-containers-policy-driven, 2026-microsoft-windows-security-ignite-2026

Sources the team decided to take in: the agent sandboxes that exist today. Created: five source pages (all read in full), the system pages [[openshell]] and [[mxc]]. Changed: [[broker]] (a row on sandboxes with default-deny and credential placeholders, a paragraph, an open point on agent-written proposals), [[agent-operating-systems]] (two rows, a bullet), [[landlock]] (its use in OpenShell), index, rings. Both sandboxes are described by their vendors only; none of the sources names a proof, audit or adversarial test. They hold the policy outside the agent, deny outbound traffic or declare resources per workload, and describe no grant bound to the data of one call. The paper's Section 6 says hardened Linux leaves out the authority an agent holds over credentials and outbound traffic; our reading is that the sources make that clause narrower than written. The paper is not changed by this ingest.

## [2026-11-21] ingest | 2025-chen-atmosphere-practical-verified, nd-mars-research-atmosphere, 2026-zhao-agate-capability-microkernels, 2026-li-formal-methods-harness, 2026-chen-typego-os-runtime, 2026-mohammadi-irreversibility-budget, 2026-zheng-llm-agent-capabilities, 2026-lourenco-securing-agentic-ai

Sources the team decided to take in: the research neighbours that exist today. Created: eight source pages (the Atmosphere paper, TypeGo and the irreversibility budget read in part; the others in full), the system pages [[atmosphere]], [[agate]], [[specos]], [[typego]] and [[intentcap]]. Changed: [[broker]] (two table rows, four paragraphs, an open point), [[agent-operating-systems]] (four rows, two bullets, the count of designs), [[kernel]] (a row on a verified Rust kernel), [[verus]], [[proof-automation]], [[real-time-loops]], index, rings. Atmosphere's paper and its project page give different proof-to-code ratios (3.32 to 1 and 7.5 to 1); the page uses the paper's and names the other. None of the workshop papers claims a proof of its kernel or checker; IntentCap is the nearest published neighbour of the broker, and Agate of the broker's shape on a kernel. The paper is not changed by this ingest.

## [2026-11-22] ingest | 2026-xu-safel4-rethinking-safe, 2026-wang-agentic-os-kernel, 2026-chen-ravel-asynchronous-rolling

Sources added to the pool today, daily run. Created: three source pages (safeL4 and IntentOS read in part, RAVEL in full; no claim rests on the unread parts). Changed: [[memory-safe-code]] (a bullet on a Rust microkernel without hardware isolation), [[agent-operating-systems]] (a row), [[kernel]] (an open point), [[action-chunking]], [[real-time-loops]] (rows and an open point), index. The PDF of IntentOS carries an arXiv stamp of 2 August 2026 under an identifier of the November series; the page says the date is not settled. No question for the team.

## [2026-11-22] ingest | 2026-wang-real-time-robot, 2026-liu-learning-native-continuation, 2026-sel4-sel4-16-0

Backlog, in the order of the rings; no decision is open, so the limit did not hold. Created: three source pages; REMAC and the news page read in full, Legato without the appendix, which its PDF does not contain. Changed: [[action-chunking]] (three 2026 policy-side answers to delay and the claims against RTC), [[real-time-loops]], [[sel4]] (a section on the 2026 releases), [[microkit]] (2.3.0), index, rings. The pool title of 2026-sel4-sel4-16-0 says "seL4 16.0.0 release", but the snapshot is the whole 2026 news page; the source page says so. No question for the team.

## [2026-11-23] lint

Monday pass. `wiki_lint.py` found nothing. Reading half: the index's source counts were compared with the front matter of every concept, system and design page; one disagreed ([[wcet-analysis]], 6 in the index, 7 in the front matter) and is fixed. No `drafted` page was held back for a reason that is older than today's ingest. Contradictions between pages and claims replaced by newer sources were not searched page by page; left open for a fuller pass. Nothing new under Needs a decision.

## [2026-11-23] ingest | 2026-kurd-cheri-standardisation-status, 2025-cheriot-cheriot-isa-1, 2026-owasp-owasp-mcp-top

Backlog, in the order of the rings; no decision is open, so the limit did not hold. Created: three source pages, all read in full; the OWASP page rests on a security vendor's blog summary, not on OWASP's own text, which the pool lacks (a candidate for the pool: the OWASP MCP Top 10 project page). Changed: [[cheriot]] (a section on ISA 1.0, the standardisation question with its April 2026 stage), [[model-context-protocol]] (a paragraph on the OWASP list), [[2026-moore-cheri-is-being]] (links the talk it points to), index, rings. Kurd's slides place the RISC-V CHERI specification in architecture review before its freeze, with their own timetable marked out of date; no later source is in the pool, so whether CHERI for RISC-V is ratified now is not answered. The paper's "being standardised" and "under way" hold against all three. No question for the team.

## [2026-11-24] ingest | 2026-elisa-enabling-linux-safety, 2025-hu-vlsa-vision-language, 2026-park-your-model-already

Backlog, in the order of the rings; no decision is open, so the limit did not hold. Created: three source pages (all read in full; the VLSA and KNOWS references and KNOWS's appendix equations not read, no claim rests on them), the system page [[elisa]] and the concept page [[control-barrier-functions]], which three pages needed. Changed: [[safety-path]] (a paragraph on two more barrier filters, a line on ELISA), [[real-time-loops]] (per-step costs of the two filters), [[safety-certification]] (a bullet on ELISA), [[preempt-rt]] (a link), index, rings. The ELISA source is a press release; it names no standard and no certificate. The VLSA abstract's "nearly 10%" and "over 50%" differ from the table, and the KNOWS headline of 43 per cent is a difference in percentage points against the authors' own reconstruction of the earlier design; both pages say so. No question for the team.

## [2026-11-25] ingest | 2026-tsinghua-libero-safety-comprehensive, 2026-unverified-silent-failures-physical, 2026-unverified-autoreal-sel4-proof

Backlog, in the order of the rings; no decision is open, so the limit did not hold. Created: three source pages, each read in part (LIBERO-Safety without its training and suite appendices, the review without its literature map and simulator sections, AutoReal without its appendices; no claim rests on the unread parts). Changed: [[control-barrier-functions]] (a chunk-level filter, the review's caveat on guarantees), [[proof-automation]] (a bullet on AutoReal), [[safety-path]] (the review and the benchmark). Checked: the text of LIBERO-Safety says π0.5 is best in all suites and levels, while its Table 3 shows OpenVLA-OFT higher in several cells; the page says so. The pool entries of the review and of AutoReal had placeholder authors and titles; the pages follow the PDFs. Nothing under Needs a decision.

## [2026-11-26] ingest | 2026-yu-safe-night-vla

Source added to the pool today, daily run. Created: one source page, read in full except the references. Changed: [[control-barrier-functions]] (a fifth filter, in joint space on modelled boundaries; a blocked policy keeps proposing the same action), [[safety-path]] (a paragraph with our reading on the filter's geometry), index. The paper states no theorem for its filter and reports success rates, not collision counts; the page says so. No question for the team.

## [2026-11-26] ingest | nd-coreboot-payloads, nd-coreboot-amd-psp, nd-coreboot-intel-fsp

Backlog, in the order of the rings (firmware and boot, periphery); no decision is open, so the limit did not hold. Created: three source pages (the AMD page read partly: overview, structures, tools and references, not the byte layouts of every entry type) and the system pages [[amd-psp]] and [[intel-fsp]]. Changed: [[coreboot]] (a section on payloads, the PSP and the FSP, the documentation's licence), [[root-of-trust]] (an open point), [[bootloader]] (a PC row entry on payloads), index, rings. The payloads page does not say whether SeaBIOS can start Multiboot kernels, so whether a zOS loader can start a Microkit image from coreboot stays open. All three pages are coreboot's documentation, not AMD's or Intel's. No question for the team.

## [2026-11-27] ingest | 2026-fu-cari-cross-boundary

Source added to the pool today, daily run. Created: one source page, read in part (the appendices not read; no claim rests on them). Changed: [[prompt-injection]] (a paragraph on injection through a peer component's runtime feedback), index. The [[broker]] page stands at 19,995 bytes, 5 under the build's limit of 20,000, so the row planned for it was left out; the page wants splitting before it can take more (the case is on the source page and in prompt-injection). The attack set-up is synthetic and the defences tested are system prompts only; the page says so. No question for the team.

## [2026-11-27] ingest | nd-intel-fsp-binaries, nd-amd-opensil, nd-me-cleaner

Backlog, in the order of the rings (firmware and boot, periphery); no decision is open, so the limit did not hold. Created: three source pages, all read in full (short READMEs), and the system pages [[intel-me]] and [[amd-opensil]]. Changed: [[intel-fsp]] (Intel's binary repository), [[amd-psp]] (a pointer to openSIL), [[coreboot]] (a sentence on the ME), [[root-of-trust]] (the PC open point now names ME, FSP binaries and openSIL), index, rings. The me_cleaner page is the project's own account of the ME, not Intel's; the openSIL README is undated and its roadmap line "trending 2026" was not checked. The licence of Intel's binaries is not stated in the source. No question for the team.

## [2026-11-28] ingest | 2026-agouzoul-understanding-asynchronous-inference

Source added to the pool today, daily run (a May 2026 preprint found late). Created: one source page, read in part (main text; appendices and references not read; no claim rests on them). Changed: [[action-chunking]] (a paragraph on the four-way comparison), [[real-time-loops]] (a table row and an open point), index. The fact check flagged 19 points, among them wrong GPU use, a lost "primarily", cost ratios worded as additions, and an overstated "every method degrades"; all fixed. The paper compares methods in simulation with fixed delays and uses privileged future states for VLASH on LIBERO; the page says so. No question for the team.

## [2026-11-28] ingest | nd-heads, nd-linuxboot, nd-oreboot

Backlog, in the order of the rings (firmware and boot, periphery); no decision is open, so the limit did not hold. Created: three source pages, all read in full (the Heads page's linked talks and articles not read; its talk summaries are the wiki's own words) and the system pages [[heads]], [[linuxboot]] and [[oreboot]]. Changed: [[coreboot]] (a paragraph on the three), [[bootloader]] (a bullet and sources), index, rings. The fact checks flagged about 25 points, mostly lost hedges ("plans to support", "primarily", "in many cases"), a wrongly dated LinuxBoot claim and unmarked inferences; all fixed. Open: Heads' and oreboot's licences and release states are not in the sources, and whether Heads' flash write protection holds on each board is unanswered. No question for the team.

## [2026-11-29] ingest | 2026-cao-anytime-valid-runtime

Source added to the pool today, daily run. Created: one source page, read in part (main text and conclusion; proofs and most appendix tables not read; no claim rests on them). Changed: [[simplex]], [[safety-path]] and [[control-barrier-functions]] (a monitor of the certificate, with its limits), index. The statistic bounds false alarms, not missed detections, and the experiment is in simulation with six hand-picked faults; the pages say so. No question for the team.

## [2026-11-29] ingest | nd-dasharo-overview, nd-apple-boot-apple-silicon, nd-apple-startup-disk-policy

Backlog, in the order of the rings (firmware and boot, periphery); no decision is open, so the limit did not hold. Created: three source pages, all read in full (single documentation pages), and the system page [[apple-silicon-boot]]. Changed: [[coreboot]] (the supported boards and openness table), [[heads]] (a laptop package), [[bootloader]] and [[root-of-trust]] (a paragraph each), index, rings. The Dasharo page, contrary to the pool's note, says nothing about measured or verified boot; the page says so. The Apple pages are Apple's own words and say nothing on proofs. nd-asahi-m1n1 and the TCG profile remain in the backlog. No question for the team.

## [2026-11-30] lint

Monday lint. `wiki_lint.py` found nothing. The reading pass found no contradiction between pages and no `drafted` page held back for a reason that no longer holds. Fixed: seven first mentions that named a concept without linking it (verified boot on [[coreboot]], IOMMU on [[lionsos]] and [[memory-safe-code]], WCET on [[tf-a]], [[cheriot]] and [[real-time-loops]], Simplex on [[real-time-loops]], MCP on [[agent-operating-systems]]). Left open: the confused deputy is named but not linked on [[broker]], which stands at 19,995 bytes, 5 under the build's limit; the page wants splitting before it can take the link (as already noted on 2026-11-27). No question for the team.

## [2026-11-30] ingest | nd-asahi-m1n1, 2023-tcg-pc-client-firmware-profile, nd-openbios

Backlog, in the order of the rings (firmware and boot, periphery, then history); no decision is open, so the limit did not hold. Created: three source pages and the system page [[openbios]]. The TCG profile was read in part (front matter, Sections 2 and 3; the event-log structures, SPDM material and maintenance sections not read), the other two in full. Changed: [[apple-silicon-boot]] (a section on m1n1), [[measured-boot]] (the PC profile), [[coreboot]] (OpenBIOS and the PCR layout), [[bootloader]], [[root-of-trust]], index, rings. The fact check flagged eight points (an inference worded as the source's, a goal read as a support list, a dependence stated without its hedge, two absence claims wider than the part read); all fixed. The title page of the TCG profile is dated 4 December 2023; whether a newer version exists was not checked. Coreboot's documented default PCR layout differs from the profile's table; neither source says how a verifier reconciles them, and the pages say so. No question for the team.

## [2026-12-01] ingest | 1966-dennis-programming-semantics-multiprogrammed, 1972-anderson-computer-security-technology, 1982-lamport-byzantine-generals-problem

Backlog, in the order of the rings (history and setting); no decision is open, so the limit did not hold. 2001-sha-using-simplicity-control stays blocked (no open copy) and was skipped. Created: three source pages and the concept pages [[reference-monitor]] and [[byzantine-faults]]. Dennis and Van Horn and Lamport et al. were read in full, Anderson's volume in part (the sections on the monitor, the plan and certification; the rest of the report was not read, and no claim rests on it). Changed: [[object-capabilities]] (an Origin section) and [[kernel]] (how Section 1 of the paper uses Anderson and Lamport). The fact check by a second agent flagged 13 points across the pages, among them a dropped exception in a Lamport sentence, a section reference that belonged to §7.5, a quotation altered in its parenthesis, a merged pair of statements about descriptor machines and two unmarked inferences; all fixed. Findings on the paper's use: Section 2.4 calls a capability an "unforgeable token" after citing Dennis and Van Horn; the article does not use the word. No question for the team. Pool candidates: none.

## [2026-12-02] ingest | 2026-girrens-spa-securing-persistent, 2026-stanley-ai-agent-execution, 2025-gaire-systematization-knowledge-security

Sources added to the pool today, daily run (the MCP survey is from December 2025, found late). Created: three source pages, each read in part (main text, evaluation and limits; proofs, appendices and most of the survey's threat sections not read; no claim rests on them). Changed: [[information-flow-control]] (plan-first and cross-task labels; an open question on the utility price), [[model-context-protocol]] and [[prompt-injection]]. A second agent's fact check flagged 13 points on the pages (one wrong reading of the survey's forecast, a baseline-utility figure called a rejection rate, unmarked inferences, missing qualifiers on the mode of the figures); all fixed. No question for the team.

## [2026-12-02] ingest | 1991-torvalds-posting-comp-os, 1993-liedtke-improving-ipc-kernel, 1999-dibona-open-sources-voices

Backlog, in the order of the rings (history and setting); no decision is open, so the limit did not hold. Created: three source pages. The Torvalds page rests on a 2021 news article that quotes the posting, the Liedtke page on a scan with garbled digits read in part, the DiBona page on the first messages of the thread. A second agent's fact check flagged 15 points (section references, a few unmarked inferences, two negative claims about the thread that the unread part could contradict, one answer attributed to the wrong point); all fixed. Changed: none in substance. One question for the team, on the paper: its Section 2.1 cites the DiBona appendix for sentences about researchers' opinion and the GPL that the appendix does not contain.

## [2026-12-03] ingest | 2026-paraskevopoulou-machine-generated-machine, 2026-kim-translation-validation-llvm, 2026-yan-acting-while-understanding

Sources added to the pool today, daily run. Created: three source pages, each read in part (the formal sections of the first two and the method of the third only in outline; the pages say so). Changed in substance: [[proof-automation]] (two bullets: an agent's compiler proof that once weakened a statement, and R2C2), [[memory-safe-code]] (translation checked by proof), [[action-chunking]] (a split of slow meaning from fast actions). The second agent's fact check flagged 20 points on the three source pages and the concept additions, mostly hedges, wording and one contradiction with an appendix; all fixed. No question open.

## [2026-12-03] ingest | 2016-heiser-l4-microkernels-lessons, 2016-w3c-25-years-ago

Backlog, in the order of the rings (history and setting); the limit did not hold (one open needs-decision issue). 2017-tanenbaum-open-letter-intel was written but is held back, see the next entry. Created: two source pages. Changed in substance: [[sel4]] (family and history, 2013 IPC figures, the 2016 multicore options), [[pikeos]] (origin), [[drivers]], [[iommu]], [[wcet-analysis]], [[mixed-criticality]], and the pages on [[1993-liedtke-improving-ipc-kernel]] (the pending note on the 10 to 20 factor is resolved) and [[2009-klein-sel4-formal-verification]]. The fact check flagged 15 points, mostly lost hedges and attributions; all fixed.

## [2026-12-03] ingest | 2017-tanenbaum-open-letter-intel (held back)

Not worked in today. The letter's second note speaks of a "spy engine" and of people's control of their computers, which touches surveillance and an assessment of a company; under 'When to stop and ask' the question whether and how the page covers it goes to the team. The source stays unmarked in `rings.md`. A second question concerns the paper: Section 6 says the licence mattered for MINIX inside Intel's Management Engine, and the letter is more hedged.

## [2026-12-04] ingest | 2026-qu-securing-llm-agents, 2026-zhang-agate-provenance-based, 2026-wang-evolution-under-fire, 2026-fan-safevla-bench

Sources added to the pool today, daily run. Created: four source pages, all read in full and `reviewed` after the second agent's fact check (it flagged 7, 8, 4 and 6 items, all fixed; for the position paper the ratings in Table 3 were re-read from the PDF image). Changed in substance: [[prompt-injection]] (three paragraphs: judgment manipulation, a gate with a measured bypass, harnesses found by search), [[information-flow-control]] (scale limit of hand-written policies; content matching instead of labels), [[agate]] (a second, unrelated AGATE), [[openshell]], [[landlock]], [[safety-path]] (task success says little about safety), the LIBERO-Safety and VLSA source pages. No question for the team. Not changed: [[broker]], which is 5 bytes under the build's 20 KB limit and cannot take a new line; the new sources link to it from their own pages. Candidates for the pool named on the SafeVLA-Bench page: SafeVLA, ROVER, SafeManip and others.

## [2026-12-04] ingest | 2012-felt-android-permissions-user, 2017-fonseca-empirical-study-correctness

Backlog, in the order of the rings (history and setting); the limit did not hold (three open needs-decision issues). Created: two source pages, both `read: partial` and `reviewed`: Felt rests on the abstract page only (the report's PDF host was not reachable), Fonseca on a blog summary. Changed: [[functional-correctness]], [[static-system]], [[drivers]] (bullets on bugs at the seams, marked as our reading where they carry over to zOS). The paper cites the blog summary as "Proc. EuroSys '17"; the page says so. 2017-tanenbaum-open-letter-intel stays held back (open issue on the letter's note); 2001-sha-using-simplicity-control has no open copy and was skipped.


## [2026-12-05] ingest | 2026-alhindi-taming-ai-agents, 2026-lu-capbuddy-efficient-physical

Sources added to the pool today from the arXiv sweep's queue, daily run. Created: two source pages. The Alhindi preprint on agent teams on seL4 was read in full; CapBuddy `read: partial` (the later evaluation and appendix skimmed, and the page says so). Changed in substance: [[agent-operating-systems]] (a table row and the seL4 count), [[prompt-injection]] (a paragraph on a kernel-enforced limit on AgentDojo), [[sel4]] (the cost of a user-level allocator), [[microkit]] (source listed). The second agent's fact check flagged 7 points on the Alhindi pages (an addition read as a sum, a rate base, a "future work" the source does not state, a table reference) and 10 on CapBuddy (a simulated Linux comparison, a worst-case framing, a range the abstract states narrower than the figures, a 40.1 per cent that holds for allocation only, an unmarked inference about the library OS); all fixed. No question for the team.

## [2026-12-05] ingest | nd-apple-xnu-kernel-source, 2025-anthropic-donating-model-context, 2025-leemhuis-zahlen-bitte-linux

Backlog, in the order of the rings (the paper's own references); the limit did not hold (five open needs-decision issues, not more than five). Created: three source pages, each full text of a saved web page. Changed: [[kernel]] (how the paper uses Leemhuis and Apple's README), [[model-context-protocol]] (donation to the Agentic AI Foundation), [[sel4]] (XNU as Mach's continuation, hedged). The fact check flagged 7 points (a governance claim stronger than the announcement, "says nothing about security", two lost hedges in Leemhuis, a compressed claim about loaded modules, an inference in the sel4 sentence); all fixed. Findings on the paper's use: Section 2.1 says Mach survives "mainly" inside XNU, and the README supports only the hybrid and the Mach origin; Section 3 says MCP is "governed by" the foundation, and the announcement says it was donated and that its governance model stays unchanged. Both are wording matters, no question raised.

## [2026-12-06] ingest | 2026-liu-corefi-core-calculus, 2026-zhao-aegis-os-transactional

Sources added to the pool today from the arXiv sweep's queue, daily run. Created: two source pages, both `read: partial` (the formal sections of CoreFi, the design sections and most experiments of Aegis OS; the pages say so). Changed in substance: [[microkit]] (a third-party formal model with deadlock-freedom and determinism proofs), [[agent-operating-systems]] (a table row and the counts). The second agent's fact check flagged 11 points on the two pages and the new passages (a dropped well-formedness condition, a hedge on deadlock freedom, prompt-rate figures that mixed controlled and real traces, a count read as a measurement, a repository named on the wrong page, an unmarked comparison); all fixed. No question for the team.

## [2026-12-06] ingest | 2023-eu-machinery-regulation-2023-1230, 2025-iso-iso-10218-2025, nd-tinkerforge-servo-bricklet-2

Backlog, in the order of the rings (history and setting); the limit did not hold (five open needs-decision issues, not more than five). Created: three source pages. The regulation is read in part (recitals 54 and 55, Articles 25 and 54, Annex I, the relevant entries of Annex II, Annex III 1.1.9 and 1.2.1), ISO 10218 only through a certification body's summary of it, the Servo Bricklet through its README. Changed in substance: [[safety-certification]] (two bullets and an open question), [[safety-path]] (what the regulation and the paper's reference say). The fact check flagged 3 points on these pages (a dropped condition on safety limits in two summaries, a wrong section number for the first-robot sketch); all fixed. One question for the team, on the paper: the text of the regulation read here gives a different day of application from the one in the paper's reference line. Not worked in: 2026-pib-pib-backend-software (fourth in the ring, left for the next run), 2017-tanenbaum-open-letter-intel (held back, open issue) and 2001-sha-using-simplicity-control (no open copy).

## [2026-12-07] lint

Mechanical lint (`paper/wiki_lint.py`): nothing found. Reading half, done by searches for terms used across pages and by reading the pages concerned, not by a full read of every page: no `drafted` page is held back; no contradiction or replaced claim found in the pages read. Found: translation validation is named on ten pages without a page of its own; fixed by [[translation-validation]] and links from [[wcet-analysis]] and [[proof-automation]]. Left open: CAmkES is named on ten pages without a system page; it needs a source read first and waits for a later run. Nothing for the team.

## [2026-12-07] ingest | 2026-iammongkol-access-control-verified, 2026-wang-compcert4lean-porting-verified

Sources added to the pool today (one from the arXiv sweep's queue, one from the search on verified compilation), daily run. The limit held the backlog back: six open needs-decision issues. Created: two source pages, both `read: partial` and `reviewed`, and the concept page [[translation-validation]]. Changed: [[proof-automation]] (a migration case), [[reference-monitor]] (a verified HTTP gate on seL4), [[wcet-analysis]] (a link). The second agent's fact check flagged 10 points (the byte block was described as built by the verified extractor, an unsupported statement on validation, a section reference, a missing endpoint qualification, a partitioned configuration presented as the deployed one, the paper-proof share of Theorem 3.9, "sound" for "secure", results of one model quoted without the other two); all fixed. No question for the team.

## [2026-12-08] ingest | 2026-zhou-rain-agentic-proof, 2026-mohammadi-irreversibility-budget

Source added to the pool today (RAIN, from the search on AI-generated proofs), daily run; the second is an already pooled workshop paper whose arXiv version (2609.00275) was found and read in full, which replaces the earlier partial reading. The limit held the backlog back: six open needs-decision issues. The sweep window held no new hits. Created: one source page. Changed: [[2026-mohammadi-irreversibility-budget]] (rewritten from the full text: mechanism, guarantee and its four assumptions, simulation figures, mispricing, liveness), [[proof-automation]] (a bullet on RAIN). No question for the team.

## [2026-12-11] ingest | 2022-macenski-ros2-design-architecture, 2019-casini-ros2-response-time, 2022-deng-insecurity-secure-ros2, 2020-kolak-ros-ecosystem-village, 2024-studer-securing-ros-sel4, 2026-osrf-ros-metrics-report, 2024-osrf-osra-faq, 2021-pangercic-apex-ros2-iso26262, 2024-royce-rosa-robot-agent, 2026-cardenas-rosclaw-agentic-control

A session's research on ROS as a place where zOS could show itself in robots: ten sources added to the pool and worked in, and the slides of [[2026-lide-arsenal-assured-robotics]] read, which turns that page from abstract-only into `progress`. Created: ten source pages and the system pages [[ros]] (glossary: ROS 2) and [[dds]] (lexicon: DDS). Changed in substance: [[sel4]] (two ROS projects), [[real-time-loops]] (the ROS 2 executor's scheduling), [[safety-path]] (a certified ROS 2 fork, safety functions left in the VM), [[safety-certification]] (the fork's certification), [[reference-monitor]] (agents that guard their own calls); links from [[pikeos]] and [[mixed-criticality]]. On 2026-12-12 a second agent with fresh context checked every new and changed page against the source texts; it found 39 points (3 wrong, 2 wrong references, the rest drift, missing attribution, or content lost from the ARSENAL page's abstract-based version). All were fixed, the claims in dispute rechecked against the sources, and the pages set to `reviewed`. Candidates for the pool, named on pages but not read: Pichler et al. on ROS package quality (cited by Kolak et al.), the 2009 ICRA workshop paper by Quigley et al. that introduced ROS.

## [2026-12-12] ingest | 2026-huang-agent-runs-ring, 2026-qu-agentsos-bare-metal-rust

Sources added to the pool today (both found by the search on agent operating systems; the arXiv sweep returned nothing new), daily run. The limit held the backlog back: six open needs-decision issues. Created: two source pages, both `read: partial` and `reviewed` after a second agent's fact check (AaOS: five claims too strong or missing a hedge, all fixed, mainly that the 25 of 50 and 14 of 30 figures belong to one model; AgentsOS: about a dozen, section numbers and benchmark conditions, all fixed). Changed in substance: [[agent-operating-systems]] (two table rows, the count), [[reference-monitor]] (AaOS measured against Anderson's conditions), [[memory-safe-code]] (AgentsOS's confinement of `unsafe`). [[broker]] is not changed: the page is at the 20 KB limit, so the AaOS comparison (authority fixed at creation, outbox for irreversible effects) waits until the page is shortened or split. No question for the team.

## [2026-12-14] lint

Mechanical lint (`paper/wiki_lint.py`): nothing found. Reading half, done by searches for terms used across pages and by reading the pages concerned, not by a full read of every page: no `drafted` page is held back (only `CLAUDE.md` matches the status search); no contradiction or replaced claim found in the pages read; the seL4 statements on MCS on RISC-V and on AArch64 confidentiality already name the differing sources in [[kernel]] and [[sel4]]. Found: AgentDojo is named on 42 pages and Heptane on 8 without a page of their own, and CAmkES (left open on 7 December) on 26 still has no system page; CaMeL, Progent and FIDES are covered by their source pages. Fixed: nothing; each needs its sources read in full first (the schema's Ingest), so a page would only repeat the pages that name it. Left open: system pages for CAmkES and Heptane and a concept page for AgentDojo, for a later run. Nothing for the team.

## [2026-12-17] ingest | 2026-anthropic-model-hardware-standard, 2026-anthropic-advancing-model-hardware, 2026-arm-anthropic-join-forces, nd-arm-device-connect

A session's reading of the Model Hardware Standard (MHS), Anthropic's research preview of an interface through which agents operate physical devices, after Arm joined it on 16 December. Four sources added to the pool and worked in; Device Connect read in part at one commit. Created: four source pages and the system page [[model-hardware-standard]] (lexicon: short line), with a section on what MHS could mean for zOS, marked as a reading and not a decision. Changed in substance: [[safety-path]] (the split stated by an interface standard), [[model-context-protocol]] (MCP as one of MHS's paths). [[broker]] is not changed: the page is at the 20 KB limit, so the comparison with Device Connect's ACLs waits until the page is split. A second agent with fresh context checked every new and changed page against the source texts and the code; it found 17 points (one wrong: how Device Connect isolates tenants on MQTT; the rest claims stronger than their sources, such as plans and tests reported as support, a future tense lost, Arm's part in the networking overstated). All were fixed and the pages set to `reviewed`. Question for the team, not for the wiki: whether to take part in the preview.

## [2026-12-17] rule | the lexicon as the wiki's A to Z

The wiki had no way in by name: no search, its lists in the order the pages were written. The lexicon already held every concept and system page in one line, so it becomes the wiki's index of terms instead of a second one. Its letters now stand at the top of the wiki's front page and at the foot of every wiki page, and the contents list links to it. Seven of the eight design pages join it, two of them through their glossary terms (Static system, Root of trust). The broker page waits: one more line in its front matter would take it over the 20 KB limit, so it joins through `glossary: Capability broker` when it is split. Abbreviations get entries that point to the full term. On the front page, systems and concepts are sorted by name, sources by year. Rule changed in `CLAUDE.md`, "Pages".


## [2026-12-18] ingest | 2026-goo-resource-not-list

Source added to the pool today (found by the arXiv sweep), daily run. The limit held the backlog back: six open needs-decision issues. Created: one source page. Changed: [[agent-operating-systems]] (a bullet on the criterion of the review load placed on a person). [[broker]] is not changed: the page is at the 20 KB limit. No question for the team.

## [2026-12-20] ingest | 2026-chaklosh-agents-model-attacker, nd-sel4-news-proofs-robust, 2026-heiser-preventing-os-exploits

Sources added to the pool today (from the search on defences for agents, the seL4 news page and the Trustworthy Systems publication list), daily run. The limit held the backlog back: six open needs-decision issues. Created: three source pages. Changed: [[prompt-injection]] (a paragraph on defences tested against the agent's own model), [[functional-correctness]] (a bullet on the statement of the top-level theorem), [[sel4]] (a paragraph on the 18 December news item) and [[drivers]] (the device-specification row). The seL4 item is the project's own account and the blog post it answers was not found, so the pages attribute it and say the fix was not seen. The article by Heiser et al. is read from its abstract only.

## [2026-12-20] ingest | 2026-horowitz-three-specification-bugs, 2026-klein-llm-safe-sel4

A session's correction of the morning's pages on the seL4 news item. The news item does link to two pages, Klein's post on proofcraft.org and the list of l4v pull requests, and the blog post it answers was found: Horowitz and Dodds, Oath Technologies. Both posts added to the pool and worked in; the l4v pull requests #1123, #1125, #1129, #1139, #1143, #1156, #1172, #1173, #1182, seL4 #1861, l4v commits 85d8ebdc57, 074c136be9 and d4fff4bd7f and the l4v README were read on GitHub and are cited as links, not pool entries. Created: two source pages. Rewritten: [[nd-sel4-news-proofs-robust]] (its claims of no links and no blog post were wrong; its inference that non-vacuity was unfinished holds for the security theorems, the machine-operation assumptions and the MCS branch, not for functional correctness). Changed: [[sel4]], [[functional-correctness]], [[proof-automation]], [[kernel]] (an open point on which theorems have a witness) and [[2026-proofcraft-sel4-security-proofs]] (the confidentiality locales of l4v were weaker than intended until November 2026). A second agent with fresh context checked every new and changed page against the sources and GitHub: no wrong figure, date or quotation; ten points fixed (two claims stronger than their source, one unmarked inference, seven minor: attribution, structure, missing links). Pages set to `reviewed`. Questions for the team, on the paper only: whether its sentence on what seL4's proof shows should name the proof's assumptions, and whether the seL4 case belongs in its paragraph on seams and specifications.

## [2026-12-20] ingest | 2026-anthropic-rattle, 2026-anthropic-llms-formal-verification, 2026-valauskas-bugs-verified-parser, 2026-deepmind-alphaproof-code, 2026-lean-fro-riemann-hypothesis, 2026-hn-anthropic-rattle-language

A session's reading of Anthropic's Rattle, committed on 17 December 2026 and public by 18 December, and of the work around it. Six sources added to the pool and worked in; the repository is read in part, its key documents at commit `3237c1496`, and nothing in it was built or run. Created: six source pages and three system pages, [[rattle]], [[antt]] and [[rattle-x86-model]] (lexicon: short lines), with a section on where Rattle comes from and one on what it could and cannot mean for zOS, both marked as readings. Changed in substance: [[proof-automation]] (a section on proofs at industrial scale in late 2026), [[functional-correctness]], [[memory-safe-code]], [[translation-validation]], [[verus]], [[sel4]] (Anthropic's cost figure), [[ai-vulnerability-discovery]], and the open points of [[kernel]] and [[drivers]]; no design page changes state. The seL4 release thanks to Anthropic were already cited on [[sel4]] from [[2026-sel4-sel4-16-0]]. [[broker]] is not changed: the page is at the 20 KB limit, so the reading that Rattle's linear types and functional contracts fit the broker's kind of logic waits until the page is split; it stands on [[rattle]] meanwhile. The Oath Technologies post on seL4's specification bugs is named in prose with its address, because its wiki page is being written on another branch. Candidates for the pool: Gavin Ray's prototype that runs Rust through Charon and Aeneas into AnTT (20 December), Serokell's commentary on Anthropic's October proofs (5 November), the Lean repository `lsernau/grh-lean` that AnTT's demo translates, and the technical paper behind AlphaProof Code. Questions for the team: whether zOS should treat Rattle as something to follow or to adopt for any part, and whether the paper's Section 2.3 should cite the 2026 industrial proofs. A second agent with fresh context checked every new and changed page against the source texts and the repository's documents. It found about 35 points, all fixed: the release date taken from the commit (the repository was committed on 17 December and public by 18 December), the stale-cache hole stripped of "by hand" and "none known under Bazel", a zlib figure wrongly called a median, an unsupported claim that AnTT's GRH demo and the Lean FRO statement concern different repositories, a status line said to stand on every document, the overflow rule of the Rust dialect confused with plain Rattle's, the RISC-V model in the October post called generated, "nothing about progress" stronger than the threat model, a dropped hedge of the seL4 item, and the reading list missing documents other pages cite. All new pages are set to `reviewed`.

## [2026-12-21] lint

Mechanical lint (`paper/wiki_lint.py`): nothing found. Reading half, done by searches across pages and by reading the pages concerned, not by a full read of every page: no `drafted` page exists, so none is held back; no contradiction or replaced claim found in the pages read; the multicore row of [[sel4]] still states the verified scope as single-core, as the sources of September 2026 do. Found, as on 14 December: CAmkES (39 pages), AgentDojo (66) and Heptane (12) are named on many pages without a page of their own. Fixed: nothing; each needs its sources read in full first (the schema's Ingest). Left open: system pages for CAmkES and Heptane and a concept page for AgentDojo. Nothing for the team. No source was worked in today: the day's searches found nothing new for the pool, and ten open needs-decision issues hold the backlog back.

## [2026-12-25] ingest | 2026-sharma-agent-operating-system-layer

Source added to the pool today (found by the arXiv sweep), daily run. The limit held the backlog back: ten open needs-decision issues. Created: one source page, read in part (the layer definitions, security, federation and open-question sections; the functional chapters and appendices only searched). Changed: [[agent-operating-systems]] (a bullet on the specification). [[broker]] is not changed: the page is at the 20 KB limit. No question for the team.

## [2026-12-25] ingest | 1988-stankovic-misconceptions-real-time, 2023-corbet-real-realtime-preemption, 2024-gleixner-git-pull-sched, 2025-vda-interface-communication-automated, 2026-vda-interface-communication-mobile, nd-osrf-rmf-core-overview, 2025-grey-traffic-management-interfaces, 2020-strobel-blockchain-technology-secures, 2023-strobel-robot-swarms-neutralize, 2018-gutierrez-time-sensitive-networking, nd-ieee-time-sensitive-networking, 2026-rodriguez-martin-impact-5g-latency, 2026-chisnall-first-cheriot-silicon, nd-hensoldt-mig-v-made, 2021-hensoldt-extended-trustworthiness-binary

A session on three themes: what real time is, robots that coordinate with each other, and silicon that fixes a hardware profile. The team decided on 2026-12-25 that swarms and robot cells are scenarios built on top of zOS and change neither its base nor its claim. Fifteen sources were added to the pool and worked in; VDA 5050 3.0.1 is read in part (its message tables not read). Created: 15 source pages; the concept pages [[real-time]] (lexicon: the glossary's entry), [[multi-robot-coordination]] and [[time-sensitive-networking]] (short lines, abbreviation TSN); the design page [[many-robots]], which says what the base brings to such scenarios and what has to be built on top, with nothing built. Changed in substance: [[byzantine-faults]] (Byzantine robots in swarms), [[preempt-rt]] (its twenty years to mainline), [[cva6]] (MiG-V silicon, filling "not yet in the wiki"), [[cheriot]] (first silicon, answering an open question), [[real-time-loops]] and [[cohesix]] (links). No design page changes state. [[broker]] is not changed: the page is at the 20 KB limit, so the note that VDA 5050 grants zones with a lease expiry stands on [[many-robots]] meanwhile. Candidates for the pool: the joint seL4 Foundation and RISC-V International release of 5 May 2021 on binary verification for RISC-V, Heiser's post of 8 June 2020 "seL4 is verified on RISC-V!", LWN's briefs on the 6.12 merge (990985, 989212, 992185), and a citable textbook definition of hard and soft real time. Military swarm programmes were deliberately left out; whether they belong in the wiki is for the team. Three second agents with fresh context checked every new and changed page against the source texts and fixed about 50 points, among them guessed pronouns for an author, a deadline sentence stated as the source's that was our reading, a TSN "bound" where the source measured only a spread, a 5G maximum given for one flow only, VDA 5050's default stop on a lost release applied to the wrong zone type, mandatory fields of the Open-RMF proposal called optional, a CHERIoT chip said to run where the post says only back from the fab, and TRENTOS attributed to the wrong HENSOLDT page. All new pages are set to `reviewed`.

## [2026-12-25] query | pages after paper v0.20

A check of the wiki against paper version 2026-12-25-v0.20, merged the same day. Changed: [[real-time]], [[1988-stankovic-misconceptions-real-time]], [[2023-corbet-real-realtime-preemption]], [[2024-gleixner-git-pull-sched]] and [[many-robots]] now say where the paper cites them or takes up their subject; three of them had still said the article "can serve" as a citation, or listed the weapons paragraph as silent on swarms. No claim about a source changed; no question for the team.

## [2026-12-27] ingest | 2026-ji-real-time-vlas

Source added to the pool today, daily run. The limit held the backlog back: twelve open needs-decision issues. Created: one source page, read in part (abstract, introduction, §5, §6 and the latency appendix). Changed: [[action-chunking]] (a third kind of answer to stale inputs, a forecast of the future image), [[real-time-loops]] (one table row). No state of a design page changes. No question raised.

## [2026-12-28] lint

Mechanical lint (`paper/wiki_lint.py`): nothing found. Reading half, by searches across pages and by reading the pages concerned, not a full read of every page: no `drafted` page was held back at the start; no contradiction or replaced claim found in the pages read. Found, as on 21 December: CAmkES (13 pages), AgentDojo (23) and Heptane (4) are named on several pages without a page of their own; new: Progent (11 pages) and the Sail RISC-V model (5). Fixed: nothing; each needs its sources read in full first (the schema's Ingest). Left open: system pages for CAmkES, Heptane, Progent, and a concept page for AgentDojo. Nothing for the team.

## [2026-12-28] ingest | 2026-kaashoek-extending-concurrent-separation, 2026-suresh-agentcap-capability-based, 2026-tran-truong-delegateguard-purpose-bound

Three sources added to the pool today, daily run, found by web search. The limit held the backlog back: twelve open needs-decision issues. Created: three source pages, each read in part (the unread sections are named on the pages). Changed: [[proof-automation]] (a bullet on the xv6 proof by MIT, with its trusted base and where the agents failed), [[object-capabilities]] (a paragraph on AgentCap and DelegateGuard), [[confused-deputy]] (the delegated agent as deputy, and the limit DelegateGuard proves), [[prompt-injection]] (a paragraph). No design page changes state; [[broker]] is not changed, since the page is at the 20 KB limit, so the reading that Proposition 1 bears on what a granted channel can carry stands on [[2026-tran-truong-delegateguard-purpose-bound]]. A second agent with fresh context checked every new and changed part against the source texts and the paper: twelve points, all fixed (a wrong month for two preprints, a capability described as monitor-held that is a signed token, a claim about the unread part of a source, a "no driver" claim that the MIT proof contradicts, isolation said to be absent that the proof gives for user code, a Sail bug attributed to the wrong cause, an unsupported "applies to any grant", and "confirms" where "is consistent with" fits). All new pages are set to `reviewed`. Candidates for the pool, not yet read: AID-Guard (arXiv 2608.21159), a crypto-bound capability-token proposal (2609.30824), SafeJIT (2611.28436). Question for the team, on the paper only: whether the last sentence of Section 2.3 ("long proofs remain expensive") should take account of the xv6 proof, which closed 1.6 million lines of Rocq in 102 days with agents, for safety only.

## [2026-12-28] rule | the broker page split

The [[broker]] page had stood 5 bytes under the build's 20 KB limit since November, so newer sources were left off it and it could not join the lexicon. It is now two pages. [[broker]] keeps the job, the evidence and the open questions, and gains a section on the broker that runs in the slice, written from `slice/README.md` and `slice/src/broker.c`; the old page still said that no broker was built. The new concept page [[agent-authority-designs]] takes the comparison with other designs, moved unchanged apart from that correction, and adds five sources that had waited: AaOS, Taming AI Agents with seL4, AgentCap, DelegateGuard and Device Connect. [[broker]] also takes in Goo et al. and DelegateGuard's Proposition 1 as open questions. The added sentences rest on the wiki's reviewed source pages, not on a new reading of the sources. The lexicon links "Capability broker" to the page and has an entry "Broker" that points there; `CLAUDE.md` ("Pages") now allows `abbr:` for a short name. Both pages are `drafted` until a second, independent pass has read the new parts. No design page changes state.

## [2026-12-28] ingest | nd-isabelle-what-is-isabelle, nd-rocq-about-rocq-prover, nd-rocq-core-language, 2021-moura-lean-4-theorem, nd-lean-validating-proofs

Isabelle, Rocq and Lean were named on many pages without a page or a lexicon entry of their own; the team asked for all three. Five sources added to the pool and worked in, the last three read in part. Created: five source pages and the system pages [[isabelle]], [[rocq]] and [[lean]] (lexicon: short lines; "Coq" points to Rocq). Changed: [[proof-automation]], [[kernel]], [[antt]] and [[verus]] (links only). What the system pages say about proofs made with the three tools rests on source pages the wiki already had. All eight new pages are `drafted`: no second, independent pass has read them yet. No design page changes state. No question for the team.
