# Changes

What changed in substance, newest first: in the paper, on its page and in the project. Every change is also in the commit history; this list says what a reader or contributor should know.

**The newest entries are in [`changelog/`](changelog/), one file each, the date first in the name. This file holds the entries up to 28 December 2026.**

Format: `## <version> · <scope>`, then one paragraph. A paper version is `YYYY-MM-DD-vX.Y` and has its own PDF in `versions/`; the newest one is the version the build prints on the paper and the page. A change without a new paper version carries only its date (`YYYY-MM-DD`). Scope is `Paper`, `Site` or `Project`. The build turns both into the list at the end of the page.

## 2026-12-28 · Project

The built site is no longer kept in the repository. A workflow builds it from the sources after every merge and publishes it; pull requests now hold only what somebody wrote, and no longer conflict over generated files. The addresses on the site stay the same. The PDFs of the published paper versions remain in `versions/`.

## 2026-12-28 · Site

The wiki has pages for the three proof assistants its sources use most: Isabelle, which checks the seL4 proofs, Rocq, called Coq until 2025, and Lean. Each says what has been proved with it and what a proof in it still leaves to trust. Five sources worked in: the projects' own descriptions of Isabelle and Rocq, Rocq's manual on its kernel, the Lean 4 paper of 2021 and Lean's guide to checking a proof one does not trust. New lexicon terms: Isabelle, Rocq (with Coq pointing to it) and Lean.

## 2026-12-28 · Site

The site has a search. It covers the paper, the glossary, the two doors and every wiki page, by title, heading and full text, and opens from the contents, the A to Z line, the wiki's front page and the lexicon, or with Ctrl+K or Cmd+K. It runs in the browser on two index files the build writes, with no server and no outside service, and a page loads nothing for it until it is opened. Exact terms come first, then the design, concept and system pages, and source pages last. Without JavaScript the lexicon stays the way in.

## 2026-12-28 · Site

The wiki's broker page is split in two and can grow again. The broker page now says what the first broker in the slice does and what it leaves out; a new concept page, Agent authority designs, compares the published designs that decide outside the model what an agent may do, with five sources added from the wiki (AaOS, Taming AI Agents with seL4, AgentCap, DelegateGuard, Device Connect). In the lexicon, Capability broker links to its page and Broker points there. New lexicon term: Agent authority designs.

## 2026-12-28 · Site

The wiki ran its lint and worked in three sources: the MIT proof of the xv6 kernel on RISC-V with AI agents (MachCSL), AgentCap and DelegateGuard, two capability monitors for LLM agents. Three source pages created; four concept pages changed in substance, proof automation, object capabilities, confused deputy and prompt injection. No new lexicon terms. The lint found nothing mechanical and fixed nothing; it lists CAmkES, Heptane, Progent and AgentDojo as named on many pages without a page of their own.

## 2026-12-27 · Site

The wiki worked in one source, a December 2026 preprint on real-time VLA execution (WM4VLA), which forecasts the camera image expected when the next action chunk starts: one source page, and two pages changed in substance, the concept page on action chunking and the design page on the real-time loops. No new lexicon terms.

## 2026-12-25 · Site

The Developers page ends with the recordings: under "See it run", after the list of what works today, four videos made from this repository in QEMU and not edited, newest first, two side by side on a wide screen, each with a poster and a line on which machine it runs. The newest shows the inspector taking over the display from the zOS loader and showing the running system, then writing where it may only read: the kernel stops it, and the loop runs on (43 seconds). It ends on two pictures instead of the last one recorded: the inspector's window alone, enlarged, which is also its poster; then the stopped window beside the result the tests give for that case, quoted unedited. The page also no longer calls the broker a design without code, and its pointer to the code now covers the slice.

## 2026-12-25 · Project

The slice has a window. A fifth protection domain, the inspector, takes over the display after the zOS loader and shows, four times a second, the protection domains as the system description declares them, with priority, budget and what each may write and read, and what the system is doing: the loop's period and decision, the lease and when it ends, the joint's position against envelope and lease, and the counts of passed and held setpoints, grants, revocations and faults. It reads every slot read-only and writes only to its display, at the lowest priority on its own budget of 1 ms per 50 ms. A new test scenario shows what that buys: the inspector writes to a slot it may only read, the kernel stops it there, and the loop runs on as if nothing happened; all nine scenarios and six ablations pass with the inspector drawing. It shares its drawing code with the boot screen and costs 12,309 bytes of code, 4,927 of them glyphs; the image grows from 412,704 to 438,176 bytes, as `SIZES.md` records with every other part.

## 2026-12-25 · Project

Every part of the system is now counted in bytes in `SIZES.md`, at the root of the repository: what we wrote (the loader, the loop, the broker, the test agent and the simulated joint, with their source lines) and what we use (the seL4 kernel and Microkit's initialiser, monitor and loader), with the whole image. `slice/sizes.py` builds everything and rewrites the file, and says whether it still holds. The first count: the loader, the broker and the loop hold 14,361 bytes of code; the largest part is Microkit's initialiser, with almost twice the kernel's code; and 45 % of the image is zeros, memory that starts empty and is carried as bytes.

## 2026-12-25-v0.20 · Paper

Real time explained, robots that work together, and the question of a dedicated chip. Section 4 opens with what real time is and is not: a result counts only if it arrives in time, real time is predictability rather than speed, and it cannot be added later (Stankovic 1988), with Linux's twenty years to PREEMPT_RT in the mainline kernel as the example (Corbet 2023; Gleixner 2024). A new paragraph in Section 4, "From one robot to many", treats swarms and factory cells as applications built on top of the base: industry coordinates fleets from a centre with zone leases (VDA 5050), swarms can outvote Byzantine members (Strobel et al. 2023), and the base brings capabilities limited in scope and time, processor-time budgets and each robot's own last word, but no time bound between machines (Time-Sensitive Networking against 5G). Section 6 answers the objection that a dedicated chip would be simpler, and names robots that coordinate in the weapons paragraph. The abstract says that robots working together are built on the same base. Glossary: Hard real time, Swarm, Time-Sensitive Networking (TSN). Eight new references.

## 2026-12-25 · Site

The bootloader now starts the first slice of the system. On QEMU's `virt` machine behind OpenSBI, the zOS loader shows its screen, checks the SHA-256 of the slice's seL4 Microkit image and hands over to Microkit's loader, seL4 with MCS and the four protection domains, whose control loop then runs; `make test-chain` in `loader/` boots the good image and five images with one flipped bit, and only the good one reaches the loop. A [21-second video](assets/video/loader-slice-boot.mp4) records it: the serial console beside the loader's screen, first the image that checks out and the loop running, then the same image with one bit flipped, stopped by the loader. This is not seL4's verified configuration, whose platform is the HiFive Unleashed. Every part is now counted in bytes (`make sizes` in `slice/`): in the release build our four protection domains hold 12,846 bytes of code, the loader 7,821 bytes, the seL4 kernel 50,784 and Microkit's initialiser 95,328; the whole image is 412,704 bytes, more than half of it not code or data.

Wiki: five pages now say where paper version 2026-12-25-v0.20 cites them or takes up their subject: the concept page on real time, the source pages on Stankovic 1988, the LWN report and the pull request on PREEMPT_RT, and the design page Many robots.

Wiki: fifteen sources worked in on real time, robots that coordinate with each other, and silicon. A new concept page explains real time for readers who have not needed it: a result counts only if it arrives on time, real time is not speed, and it cannot be added later, from Stankovic's 1988 article and Linux's twenty years to PREEMPT_RT in mainline. A new design page, Many robots, treats swarms and robot cells as scenarios built on top of Silent Zero. It says what the base already brings (leases, processor-time budgets, an isolated network stack, each robot's own last word) and what has to be built on top (leases between machines, a network with a time bound, agreement under a deadline). Two more concept pages cover multi-robot coordination (VDA 5050 with its central fleet control and zone leases, Open-RMF, swarms that outvote Byzantine robots) and Time-Sensitive Networking. The pages on Byzantine faults, PREEMPT_RT, CVA6 (MiG-V silicon) and CHERIoT (first silicon) are extended. New lexicon terms: Many robots, Multi-robot coordination, Time-Sensitive Networking (TSN); Real time now links to its wiki page.

Wiki: one source worked in, AOS-0002 by Sharma and Shah, a four-layer specification for agent operating systems read in part; one source page created and the page on agent operating systems extended. The ten open needs-decision issues held the backlog back.

## 2026-12-21 · Site

Wiki: Monday lint. The mechanical check found nothing, and the reading check found no contradiction, no replaced claim and no held-back page; CAmkES, AgentDojo and Heptane are still named on many pages without a page of their own, which waits for their sources to be read. No source worked in.

## 2026-12-20 · Site

Wiki: Anthropic's Rattle and the year of machine-written proofs. Six sources worked in: the Rattle repository (a Rust-like language whose contracts are proved down to x86-64 Linux executables, with the proof assistant AnTT and a formal model of x86 and Linux; a research preview, not maintained and not security audited), Anthropic's October post on Claude-written proofs about compiled binaries, Google DeepMind's AlphaProof Code, the Lean FRO's statement on the Lean proof of the Riemann Hypothesis, an outside author's three bugs in Rattle's proved parser, and the main Hacker News thread for the developers' answers. Created: six source pages and three system pages, on Rattle, AnTT and the x86 model, with what is proved, tested, trusted and assumed, where Rattle comes from, and what it could and cannot mean for zOS today. Changed in substance: the pages on proof automation, functional correctness, memory-safe code, translation validation, Verus, seL4, AI vulnerability discovery, the kernel and drivers; no design page changes state. New lexicon terms: Rattle, AnTT, Rattle's x86 model.

Wiki: two sources worked in, which correct the morning's entry on the seL4 news item below. Horowitz and Dodds of Oath Technologies, the blog post the seL4 news item of 18 December answers: with AI coding agents they found that a kernel invariant in seL4's proofs had been unsatisfiable since at least 2014, so the refinement theorem held vacuously, that an x86-64 interrupt bug had passed the proof through an assumed machine operation, and that x86-64 page-table invariants ruled out the real boot state; all three were fixed between 23 November and 9 December 2026. And Klein's post on making the proofs safe for untrusted proof authors, which the news item links to: non-vacuity is now proved for functional correctness on the proofs' main branch, while the security theorems, the machine-operation assumptions and the C level of the MCS branch are still to follow. The page on the news item is rewritten: it had said the item gave no links and the blog post was not found, both wrong, and that the proof of non-vacuity was unfinished, which holds only for those remaining parts. Created: two source pages. Changed in substance: the pages on the news item, seL4, functional correctness, proof automation, the kernel and the AArch64 security proofs. No new lexicon terms.

Page: what search engines read, completed. Every address in the sitemap now carries a date of last change: the lexicon and the two doors, Use and Devel, take the date of the last commit to their sources, and the paper's PDF is listed with the date of its version. The structured data names entresol, the account the repository belongs to, as publisher of the site and as author and publisher of the paper and the wiki pages.

Wiki: three sources worked in. Chaklosh et al., a preprint that tests four defences for agents (CaMeL, Progent, ROPE, FORGE) against the agent's own model and finds none both useful and safe on shell and infrastructure-as-code tasks; the seL4 project's news item of 18 December on its proofs, which reports a vacuous top-level theorem statement, fixed, and a proof of non-vacuity under way; and an article by Heiser et al. on obtaining device specifications from open hardware, read from its abstract. Created: three source pages. Changed in substance: the pages on prompt injection, functional correctness, seL4 and drivers. No new lexicon terms.

## 2026-12-18 · Site

Wiki: one source worked in, Goo et al., a workshop paper that asks how much review a design places on one person. It argues that agent OS proposals provide for approval but not for that load, annotates 46 papers on what they report about human selection and names five interface requirements, among them expiring delegation, which its own prototype does not verify. Created: the source page. Changed in substance: the page on agent operating systems. No new lexicon terms.

## 2026-12-17 · Site

Wiki: the lexicon is now also the wiki's A to Z. Its letters stand at the top of the wiki's front page and at the foot of every wiki page, and each page's contents list links to it. It adds seven of the eight parts of the design (the broker follows when its page is split) and entries for abbreviations such as MCP, MHS and WCET, each pointing to its full term. On the wiki's front page, systems and concepts are listed by name and sources by year. A term in both the glossary and the wiki, IOMMU, now keeps its glossary link.

Wiki: the Model Hardware Standard (MHS) worked in. MHS is Anthropic's research preview of an interface through which AI agents discover and operate lab and factory devices, co-developed with HHMI Janelia and, since 16 December, with Arm. Four sources: Anthropic's announcement, its post on Arm, Arm's announcement, and Arm's open-source Device Connect, read in part. Created: four source pages and the system page on MHS, which says what is published (limits per device, permissions set by owners, no word on what enforces them, nothing on grants that expire or are revoked) and discusses, as a reading, what MHS could mean for zOS and how the two might fit together. Changed in substance: safety path and Model Context Protocol. New lexicon term: Model Hardware Standard.

## 2026-12-14 · Site

Wiki: lint pass of 14 December. The mechanical lint found nothing; the reading half found no contradiction and no held-back draft, and fixed nothing. Left open for a later run: system pages for CAmkES and Heptane and a concept page for AgentDojo, which several pages name without a page of their own.

## 2026-12-12 · Site

Page: the description for search engines and link previews follows the new header: an operating system for the trust turn, bare minimum, verified, real-time. The preview image now shows the 1991 line, the name with its subline and the three pillars.

Page: the header reworked. The 1991 line is now explained beneath it: Tim Berners-Lee announced the World Wide Web, written on a NeXT computer, and weeks later Linus Torvalds shared the first lines of his hobby OS. The subline reads "An operating system for the trust turn", followed by one paragraph on the turn: AI agents act for us, write our software and see through closed programs, so trust has to rest on a verified foundation. The three core points, bare minimum, verified and real-time, now stand side by side as pillars with one short text each. The status paragraph moved into the activity band as its first row. All five languages updated.

Wiki: the pages of 11 December on ROS and DDS checked against their sources by a second agent with fresh context and set to `reviewed`. Changed in substance: the ten ROS source pages, the ARSENAL page (the abstract's report of a proof of concept for each configuration restored), the system pages ROS 2 and DDS, real-time loops (the executor's polling points exclude timers), safety path and safety certification (one known certification of ROS 2, of 24 packages from ROS 2 and the vendor), and seL4. Corrected: a threat model, section references, hedges and venues.


Wiki: two agent operating systems worked in from preprints of 9 December. AaOS runs an agent as an untrusted ring-3 program beneath a monitor on Linux, with irreversible effects held until commit and five invariants proved on a model; AgentsOS is a Rust kernel for many agents, measured for speed and memory and not for attacks. Created: two source pages. Changed in substance: the pages on agent operating systems, the reference monitor and memory-safe code. No new lexicon terms.

## 2026-12-11 · Site

Wiki: ROS, the robot middleware, worked in from ten sources: the ROS 2 review by its makers, a response-time analysis of its executor, a model-checking study that broke its security tools, a study of the ROS ecosystem, the project's 2025 usage figures, the FAQ on its governance since 2024, a vendor's account of certifying a cut-down fork to ISO 26262 ASIL D, a 2024 port of micro-ROS to seL4, and two agents that drive robots through ROS (ROSA, ROSClaw). The slides of the ARSENAL talk were read as well. Created: ten source pages and the system pages ROS and DDS. Changed in substance: seL4, ARSENAL, real-time loops, safety path, safety certification and reference monitor. New lexicon terms: ROS 2, DDS.

## 2026-12-08 · Site

Wiki: one source worked in, RAIN, an agent for Rocq proofs, and the irreversibility budget paper read again in full from its arXiv version. Created: one source page. Changed in substance: the irreversibility-budget source page (evaluation, guarantee and limits now from the full text) and proof automation (a bullet on RAIN). The backlog was held back by the limit on open decisions.

## 2026-12-07 · Site

Wiki: two sources worked in, an EverParse-verified access-control gate deployed on seL4 and the CompCert4Lean port of a verified compiler to Lean. Created: two source pages and the concept page translation validation (lexicon: translation validation). Changed in substance: proof automation (a migration case), reference monitor (a verified HTTP gate), WCET analysis (a link). The lint found one concept used on ten pages without a page and fixed it. The backlog was held back by the limit on open decisions.

## 2026-12-06 · Site

Wiki: five sources worked in, with a second agent's fact check. From the arXiv sweep, CoreFi (a calculus for Microkit components with deadlock-freedom and determinism proofs) and Aegis OS (a transactional sandbox runtime for coding agents on a conventional host); from the backlog, the EU Machinery Regulation 2023/1230, the 2025 revision of ISO 10218 as a certification body describes it, and the Servo Bricklet 2.0 firmware. Five source pages created, all `reviewed`. Changed in substance: Agent operating systems (a row for Aegis OS), Safety certification (the regulation's rules for learned safety functions, the robot standard), Microkit (the formal model), Safety path (the paper's reference to the regulation). No new lexicon terms.

## 2026-12-05 · Site

The start page names the first slice of the architecture beside the bootloader, with a chart and its code: an untrusted agent acts under a lease while a loop keeps the last word. The chart, in `slice/figure/`, shows what the joint received in three runs, drawn from the evidence the slice's tests check: a lease that expires and one that is revoked, after which the loop holds; the same run without the loop's expiry check, where the joint keeps moving; and a broker that grants beyond the envelope, where the joint stops at the envelope. Its axis counts the loop's periods, since QEMU says nothing about time. All five languages of the header.

## 2026-12-05 · Site

Wiki: five sources worked in, five source pages, none held back as drafted. Two came from today's pool additions (a preprint that runs agent teams on seL4 with each agent and tool in its own protection domain and measures attacks on AgentDojo, and CapBuddy, a user-level memory allocator on the seL4 library OS) and three from the backlog (Apple's XNU README, Anthropic's announcement that MCP moves to the Agentic AI Foundation, and Leemhuis on the size of the Linux kernel). Changed in substance: the pages on agent operating systems and prompt injection, seL4, the kernel design page (how the paper uses Leemhuis and the XNU README) and MCP. No new lexicon terms. A second agent's fact check of the pages found 24 points, mostly lost hedges, a misread sum and unmarked inferences, all fixed.

## 2026-12-04 · Project

The first slice of the system runs, in `slice/`: four protection domains on seL4 Microkit in QEMU (RISC-V). An untrusted agent asks a broker for a lease, bounded authority over one simulated joint in range, speed and time, and writes setpoints. A periodic control loop has the last word: it passes a setpoint to the joint only while a lease it has checked against its own clock covers it and the fixed safety envelope allows it, and sends the safe command otherwise. A harness checks that invariant over the joint's own record in eight scenarios (among them an agent that spins, crashes, writes where it must not, or acts at random, and a broker that grants too much), and six ablations show that each mechanism is needed: with one removed, its scenario fails. Tested in QEMU, not proven; the kernel configuration Microkit builds is not the one the seL4 proofs cover, and QEMU says nothing about timing.

## 2026-12-04 · Site

Wiki: six sources worked in (the intent-to-execution integrity position paper, the AGATE provenance gate, Evolution Under Fire, SafeVLA-Bench, and from the backlog the Android permissions study and the correctness study of verified distributed systems), six source pages created, none held back as drafted. Changed in substance: the pages on prompt injection and information-flow control (what agent defences leave open and what they cost), AGATE (a second system of the same name), the safety path (task success says little about safety), and the notes on seams in the pages on functional correctness, the static system and drivers. No new lexicon terms.

## 2026-12-03 · Site

The wiki has five new source pages and edits to ten others. New: an agent's Rocq proof for a pass of the CertiCoq compiler, which the agent once weakened unasked; R2C2, which checks LLM translations from C to Rust by agent-built proofs; a split of slow semantics from fast actions for vision-language-action policies; Heiser and Elphinstone's 2016 look back on twenty years of L4 kernels; and W3C's account of the web's first months in 1991. Changed in substance: Proof automation, Memory-safe code, Action chunking, seL4 (family and history, the 2016 multicore options), PikeOS (origin), Drivers, IOMMU, WCET analysis, Mixed criticality; the page on Liedtke's 1993 paper now settles the factor of 10 to 20. No new lexicon terms. A second agent's fact check of the five pages found 35 points, mostly lost hedges and attributions, all fixed.

## 2026-12-02 · Site

The Why, What and How on the start page are plainer now, after readers found the first wording too abstract. Why: most systems run on monolithic kernels like Linux, too large to prove correct and without a guaranteed time for a system call, and the sandboxes and guardrails for AI agents sit on top of them and fail with them. What: Silent Zero starts at the bottom, with a kernel small enough to prove, meant to run wherever AI agents can run, from desktops to servers to robots. How: it builds on what exists, with seL4 as the current base, and labels every claim proven, tested or assumed. All five languages changed.

## 2026-12-02 · Site

Wiki: six sources worked in, with six source pages. Three came from today's pool additions (SPA on plan-first information-flow control with persistent state, GAAP on private-data disclosure control, and a late-2025 survey of MCP security) and three from the backlog (Torvalds' 1991 posting through a news article, Liedtke's 1993 IPC paper, and the 1992 Tanenbaum–Torvalds debate as reprinted in 1999). Changed in substance: information-flow control, MCP, prompt injection. No new lexicon terms.

## 2026-12-01 · Site

Wiki: three sources worked in (Dennis and Van Horn 1966 on capability lists, Anderson's 1972 planning study on the reference monitor, Lamport et al. 1982 on the Byzantine generals), with three source pages and two new concept pages, reference monitor and Byzantine faults. Changed in substance: object capabilities (the 1966 origin) and the kernel page (how the paper uses Anderson and Lamport). New lexicon terms: Reference monitor, Byzantine component.

## 2026-11-30 · Site

Wiki: three sources worked in (the m1n1 bootloader of Asahi Linux, the TCG PC Client firmware profile, OpenBIOS), with three source pages and one new system page, OpenBIOS. Changed in substance: Apple silicon boot (the third-party loader), measured boot (the PC profile and coreboot's different default PCR layout), coreboot, bootloader and root of trust. New lexicon term: OpenBIOS. The Monday lint added seven missing links between pages and found nothing else.

## 2026-11-29 · Site

Every page can now be read well by search engines, link previews and AI assistants, not only the start page. Each wiki page, the lexicon and the two doors carry a link preview (title, line and image) and structured data (schema.org: the kind of page, its description, its licence, the date of its last change for wiki pages, and where it sits on the site), still without names. New: the paper's source as Markdown beside the start page (`index.html.md`), `llms-full.txt` with the paper, the doors and every wiki page in one text, both announced in `llms.txt`, and a page for addresses that do not exist. All of it is generated by `paper/build.sh`.

## 2026-11-29 · Site

The start page says first why Silent Zero exists, what it is and how it is built. Under the title, three short paragraphs headed Why, What and How replace the line about the first bootloader: operating systems too big to verify and with no proven timing are a leaky foundation that sealing agents in from above cannot fix; Silent Zero is that foundation, an operating system for the AI era wherever agents run; it builds on seL4 and labels every guarantee proven, tested or assumed. A paragraph says where things stand (one robot and one task to start with, a working paper, a first bootloader, nothing to install yet). Under the download, a signpost leads straight to the pages for users and for developers, left and right as the tabs lie. The latest changes are named on their own band now, not in the title block. All of it in the five languages of the header.

## 2026-11-29 · Site

The wiki worked in four sources: a preprint on monitoring learned barrier certificates for robot policies, and three pages on firmware (the Dasharo supported-hardware list and two Apple documents on the Mac boot process and its security policies). Four source pages and one system page (apple-silicon-boot) were created. The pages on simplex, the safety path, control barrier functions, coreboot, Heads, the bootloader and the root of trust changed in substance. New lexicon term: Apple silicon boot. The Monday lint did not run today.

## 2026-11-28 · Site

The wiki worked in four sources: a preprint comparing four ways to run robot action chunks on stale observations, and three pages on open PC and RISC-V firmware (the Heads project wiki, the LinuxBoot page, the oreboot README). Four source pages and three system pages (heads, linuxboot, oreboot) were created. The pages on action chunking, real-time loops, coreboot and the bootloader changed in substance. New lexicon terms: Heads, LinuxBoot, oreboot. The Monday lint did not run today.

## 2026-11-27 · Site

The wiki worked in four sources: CARI, a preprint on injecting instructions through the runtime feedback of a component a coding agent must call, and three READMEs on PC firmware (Intel's FSP binaries, AMD's openSIL, the me_cleaner project's account of the Intel ME). Four source pages were created, and two system pages, Intel ME and AMD openSIL. Pages changed in substance: prompt injection (a further attack path and its measured defences), root of trust, Intel FSP, AMD PSP and coreboot (what the three READMEs add). New lexicon terms: Intel ME, AMD openSIL.

## 2026-11-26 · Site

The wiki worked in four sources: Safe-Night VLA, a thermal-perception robot policy with a barrier-function filter on modelled boundaries, and three pages of coreboot's documentation on payloads, the AMD Platform Security Processor and Intel's Firmware Support Package. Four source pages were created, with system pages for the AMD PSP and the FSP. The pages on control barrier functions, the safety path and coreboot changed in substance; the root-of-trust and bootloader pages got a line each. New lexicon terms: AMD PSP, Intel FSP.

## 2026-11-25 · Site

The wiki worked in three sources from the backlog: LIBERO-Safety, a benchmark of physical and semantic safety for robot policies with a chunk-level barrier filter, a single-author literature review of runtime action authorization for physical AI, and AutoReal, a 7-billion-parameter model that proves about half of a sample of seL4 theorems in Isabelle. Three source pages were created. The pages on control barrier functions, proof automation and the safety path changed in substance; no new lexicon terms.

## 2026-11-24-v0.19 · Paper

Sections 5 and 6 now say what exists beside Silent Zero and what it does not settle. Section 5: Table 1 gains Atmosphere (a Rust microkernel verified with Verus), the agent sandboxes OpenShell and Microsoft Execution Containers, and the real-time stacks for certification, PikeOS and QNX with NVIDIA Halos. The paragraph on others building this adds Agate (a capability microkernel with a user-space broker), IntentCap (single-use capability leases checked outside the model), TypeGo and SpecOS, and says that most of these designs do not name real-time control as a goal, where it said that none does. A new paragraph describes the stacks built for certification that already sell the split between AI and safety, as their vendors describe it. Section 6: the clause on hardened Linux is narrower, because OpenShell and Microsoft's containers already deny by default and keep their policy outside the agent; what the pages read leave out is a grant bound to each call's recipient, data and parameters, and a proof of the enforcement. A new paragraph, "Certification is open", records what the seL4 Foundation's page claims and does not claim, that the sources name no seL4-based product with a safety certificate, that how a proof becomes evidence for a certification body is open, and that a certified partition for the safety loop beside Silent Zero's authority path is a possible composition. It promises no route to a certificate. Fourteen references added.

## 2026-11-24 · Site

The wiki worked in three sources from the backlog: the press release of the ELISA project of February 2026 (NVIDIA joins as a premier member), the VLSA paper with its AEGIS barrier-function layer for robot policies, and the KNOWS paper, which steers a similar filter by the policy's own attention. Three source pages were created, with a system page for ELISA and a concept page for control barrier functions. Changed in substance: the safety path (two more barrier filters, both with guarantees that depend on perception, and a line on what the ELISA source does and does not show), the real-time loops (per-step costs of the two filters) and the page on safety certification. New lexicon terms: ELISA, control barrier functions.

## 2026-11-24 · Site

The two doors say a little more. Use, "Is it certified?": still not yet and still open, now with what the sources say (commercial robot stacks list certificates or work towards them, the seL4 Foundation's page names none, how a proof becomes evidence for a certification body is open, no route to a certificate is promised) and a link to the wiki's page on safety certification. Devel has a new point, "Who else is building this", linking to the wiki's page on agent operating systems, sandboxes and the neighbouring research kernels.

## 2026-11-23 · Site

The wiki worked in three sources from the backlog: slides on the standardisation status of CHERI for RISC-V (April 2026), the CHERIoT 1.0 ISA announcement (November 2025) and a security vendor's guide to the OWASP MCP Top 10. Three source pages were created. Changed in substance: the CHERIoT page (the 1.0 release, and the standardisation state with its stage and a dated estimate, still without a ratification) and the Model Context Protocol page (a paragraph on the OWASP list and its figures). No new lexicon terms. The Monday lint found nothing by script and fixed one source count in the index.

## 2026-11-22 · Site

The wiki worked in six more sources: three that arrived in the pool today (safeL4, a Rust microkernel without hardware isolation; IntentOS, an agentic kernel inside Linux; RAVEL, rolling inference for flow-based VLA policies) and three from the backlog (REMAC and Legato, two training-time answers to delay in action chunking, and the seL4 news page for 2026). Six source pages were created. Changed in substance: action chunking (three policy-side methods and the claims they make against RTC), real-time loops (two rows and an open point), seL4 (a section on the 2026 releases), Microkit (version 2.3.0), memory-safe code, agent operating systems (a row) and the kernel page (an open point). No new lexicon terms.

## 2026-11-21 · Site

The wiki took in the research neighbours of Silent Zero: eight sources (Atmosphere, a microkernel in Rust verified with Verus, as paper and project page, and from the AgenticOS workshop at SOSP 2026 the capability microkernel Agate, the verification vision SpecOS, the robot runtime TypeGo, the irreversibility budget and two papers on capabilities derived from task intent). New pages: eight source pages and five system pages (Atmosphere, Agate, SpecOS, TypeGo, IntentCap). Changed in substance: the broker (two rows and four paragraphs, among them the nearest published neighbours of its job), agent operating systems (four rows), the kernel page (a verified Rust kernel beside seL4), Verus, proof automation and the real-time loops. None of the sources claims a proof of a broker or a control loop. No new lexicon terms beyond the system pages.

## 2026-11-21 · Site

The wiki took in the agent sandboxes that exist today: five sources (NVIDIA's overview of OpenShell, Red Hat's post on OpenShell in OpenShift AI 3.5, and three Microsoft posts on Microsoft Execution Containers from Build, from the general availability in October and from Ignite). New pages: five source pages and two system pages (OpenShell, MXC). Changed in substance: the broker (a row and a paragraph on sandboxes that deny outbound traffic by default and hold their policy outside the agent, and an open point on agent-written permission requests), agent operating systems (two rows) and Landlock. Both products are described by their vendors only, with no proof or audit named. No new lexicon terms beyond the two system pages.

## 2026-11-21 · Site

The wiki took in what exists on certified safety for robots: eight sources, among them NVIDIA's Halos for Robotics (announcement and technical blog), QNX with NVIDIA, SYSGO's PikeOS (robotics page and certification page), an analyst's ranking of robot-safety real-time operating systems, the seL4 Foundation's page on proofs and certification, and an essay on the limits of formal verification for AI safety. New pages: eight source pages, three system pages (Halos, QNX, PikeOS) and a concept page on safety certification. Changed in substance: the safety path (a certified-kernel route to the same split of AI and safety), mixed criticality (commercial systems) and seL4 (what its foundation says about certification). The sources claim certification readiness or certificates for the commercial stacks and no formal proof; the seL4 page names no certificate. No new lexicon terms beyond the concept page.

## 2026-11-21 · Site

The wiki worked in seven more sources: four that arrived in the pool today (PACE, CaMeLoT, a multi-candidate Simplex, an assurance agenda for learning-enabled systems) and three from the backlog (the seL4 time-protection and kernel-userland abstract, fence.t.s on an out-of-order core, FASTER). Seven source pages were created. Changed in substance: time protection, functional correctness, Simplex, action chunking, proof automation, prompt injection, information-flow control, the Model Context Protocol, object capabilities, the confused deputy, seL4, Microkit, CVA6, RISC-V, and the design pages on the kernel, the real-time loops, the safety path and the broker, with notes on the pages of seven existing sources. No new lexicon terms. Lint not run (not Monday).

## 2026-11-20 · Site

The page has two doors, one for the people who will run Silent Zero (Use) and one for developers and technically interested visitors (Devel). Each is a page of its own, `/use/` and `/devel/`, and each is also a sheet that slides over the start page from the edge when its tab is clicked; the start page underneath does not move. Each door lists ten or eleven points, and each point says whether it is available now, in progress, planned or an open question. A point only says available now if it points at something that exists today. The Get involved section moved from the start page onto the Devel door. English only for now.

## 2026-11-20 · Site

Wiki: six sources worked in, six source pages created (IBM's Agent-OS position paper, a barrier-function shield for VLA policies, a quantitative comparison of credible compilation and verification, OSVBench, AutoRocq, and the Pancake driver paper). Changed in substance: the pages on proof automation (two new bullets and a follow-up on the compiler work), drivers (the Pancake paper's limits), safety path and real-time loops (the shield's timings), agent operating systems and the broker (the IBM paper). No new lexicon terms.

## 2026-11-20 · Site

The page now shows its latest changes. The line in the header, which used to link to the list at the bottom, gives the date of the newest change and links to a band under the header: the date large, a strip of the last 28 days with the days on which anything changed, and the newest change of each area, the paper, the wiki and the project, each with its date. The list of all changes stays as the archive, one link away. The paper's version moved from the header line to the line with the download, next to the page count and the references, without a second word "version" in front of it. Everything is read from CHANGELOG.md and the wiki's log when the page is built, nothing is written for it, and the same repository gives the same band.

## 2026-11-19-v0.18 · Paper

Six sentences now say what their sources say. Section 2.3: the first seL4 proof covered about 7,500 of the kernel's 8,700 lines of C; Verus checked linked-list benchmarks 3 to 61 times faster than other verifiers (also in the Section 5 table). Section 3: the driver island's legacy drivers are named for the devices of the source (framebuffer, Ethernet, SD, sound), and the island leaks model context only where local inference runs behind it. Section 5: agentOS is described by what its README shows, the access date is 23 October, and Agent libOS keeps the growth of tools and skills from expanding authority by itself, where it said the authority stays fixed. Section 6: Android's result is worded as what Google reports, that a focus on new code "can work".

## 2026-11-19 · Site

One source worked into the wiki: the abstract of the ARSENAL talk (ROS 2 on seL4 for US Army ground vehicles, seL4 Summit 2026), with a note on its field of use. New pages: one source page. Changed in substance: the kernel and seL4 pages now record that the seL4 17.0.0 caveats file lists AArch64 confidentiality as in progress while the news item and the configurations page say it is proven. No new lexicon terms.

## 2026-11-19 · Site

The site can now be found and read by search engines and AI assistants, and nothing is held back: `robots.txt` allows every crawler, those for search, for answers and for training, and names the main ones so the position is on record. New: `sitemap.xml`; `llms.txt`, a short guide to the paper and the wiki in the format of llmstxt.org; a clean Markdown version of every wiki page beside it (`page.html.md`), announced in each page's head; a canonical address and a description on each page; structured data (JSON-LD) on the paper's page, without names. Built by `paper/build.sh` with the rest, so it stays current.

## 2026-11-19 · Site

Two sources worked into the wiki, both preprints on defences that check an agent's tool calls: ToolFence, which binds each sensitive argument to where its value may come from (Li et al.), and a paper on denied calls as a leak (Chinaei). New pages: two source pages. Changed in substance: the broker page (two table rows, two related entries, a new open question on what a refusal discloses); smaller changes to the pages on prompt injection and information-flow control. No new lexicon terms. The backlog stayed closed because eight decisions are open.

## 2026-11-16 · Site

Two sources worked into the wiki, both talks of the 2026 seL4 Summit read from the slides: device models taken from a device's Verilog for driver verification (Murphy) and Windows 11 booting on an x86-64 seL4 virtual machine monitor (Nguyen). New pages: two source pages. Changed in substance: the drivers page (two table rows, one open point); smaller change to LionsOS. No new lexicon terms. The Monday lint found nothing to fix; its reading half covered only the pages touched. The backlog stayed closed because eight decisions are open.

## 2026-11-14 · Site

One source worked into the wiki: Heiser's Trustworthy Systems update from the 2026 seL4 Summit, read from the slides. New page: one source page. Changed in substance: WCET analysis (the fix that made the kernel's cache analysis finish, in about an hour, against about three hours per run in the July paper) and the kernel page; smaller changes to seL4, Microkit (run-time start, stop and upgrade of protection domains, x86-64 UEFI) and LionsOS. No new lexicon terms. The backlog stayed closed because eight decisions are open.

## 2026-11-13 · Site

Four sources worked into the wiki: Heiser's 2026 overview of what seL4's proofs cover, the Synergistic Simplex preprint, the Trivet preprint on machine-built Lean proofs for LLVM transformations, and a vision paper for a personal agent OS. New pages: four source pages. Changed in substance: seL4 and the kernel (single-core scope and a third count of C lines in the first proof), LionsOS (driver size, verification expected in 2027), Simplex and the safety path (a variant in which the safety layer reads learned output), proof automation and the broker. No new lexicon terms.

## 2026-11-10 · Site

Wiki, one source worked in; the backlog waited because more than five decisions are open. Created: a source page on "Can CaMeLs Talk?" (CaMeL's guarantee fails when agents call agents, with a protocol fix for trees of agents). Changed in substance: the broker page (a new table row, a related entry and an open question) and prompt injection. The day's second source, Trivet, was worked in again on 2026-11-13; that page, with its fact check, replaced the one first written here. No new lexicon terms.

## 2026-11-09 · Site

One source worked into the wiki: the second paper of the AOS series, a reference architecture for agent systems. New page: one source page, read in part. Changed in substance: the broker (the delegation rule of the AOS paper). The day's other source, Trivet, was worked in again on 2026-11-13, and that page was kept. No new lexicon terms. The Monday lint fixed two source counts in the index and linked the IOMMU page from five pages that named it.

## 2026-11-07 · Site

One source worked into the wiki: the MOSAIC preprint, which measures attacks on coding agents made of benign command-line steps that pass state through the system, and two defences over tool calls that did not reduce them. New pages: one source page. Changed in substance: the broker (a further limit of checks at the tool-call level) and prompt injection. No new lexicon terms.

## 2026-11-06 · Site

Two sources worked into the wiki: the Agent Operating Systems design paper and the report on the Axon compiler, whose Lean proofs a coding agent wrote. New pages: two source pages. Changed in substance: the broker (a further design for the authority layer on a conventional host) and proof automation (a compiler built with machine-written proofs, a different task from the seL4 benchmarks). No new lexicon terms.

## 2026-11-05 · Site

Eight further sources worked into the wiki: the Agent libOS runtime, AgenticOS, Quine, an adaptive evaluation of out-of-band prompt-injection defences, two analyses of the Model Context Protocol (protocol and clients), the OSDI version of the neuro-symbolic seL4 proof work and the Selene benchmark. New pages: eight source pages and the concept pages Model Context Protocol and Agent operating systems. Changed in substance: the broker, prompt injection, information-flow control, object capabilities and proof automation. New lexicon terms: Agent operating systems; Model Context Protocol (MCP) now has a wiki page.

## 2026-11-05 · Site

Three sources worked into the wiki: the seL4 news item of 24 August 2026 on the finished confidentiality proof for AArch64, the FutureRTC preprint on asynchronous robot-policy execution, and the MCP-38 threat taxonomy for the Model Context Protocol. New pages: three source pages. Changed in substance: seL4 and kernel (a second source for confidentiality on AArch64), action chunking, real-time loops, prompt injection and broker (one further source each). No new lexicon terms.

## 2026-11-04 · Site

Three sources worked into the wiki: the Trustworthy Systems proof statistics for seL4, Google's 2025 report on Rust in Android, and the abstract of AutoVerus. New pages: three source pages and the concept page Memory-safe code. Changed in substance: seL4 (size, effort and bug counts of the first proof), the kernel (the paper's person-year figures now checked against the project page), proof automation and Verus. New lexicon terms: Memory-safe code.

## 2026-11-03 · Site

Six sources worked into the wiki: Microkit 2.4.0, AgentKernel, PROMISE, the Linux documentation on Landlock and on real-time preemption, and LeftoverLocals. New pages: six source pages and the system pages Landlock and PREEMPT_RT. Changed in substance: Microkit (now version 2.4.0, which closes two authority leaks of earlier releases), the static system, the broker, the drivers, real-time loops and proof automation. New lexicon terms: Landlock, PREEMPT_RT.

## 2026-11-02 · Site

The wiki checks itself. Every build now reports links to missing pages, pages missing from the catalogue or linked from nowhere, and draft pages older than a month; once a week the daily run also reads the wiki for contradictions and claims a newer source has replaced. Open questions from wiki pull requests become issues labelled `needs-decision`, and while more than five are open, the run adds only new sources and leaves the backlog alone.

## 2026-11-02 · Site

The wiki grew by three sources: Thunderclap (Markettos et al. 2019), the CHERI Blossoms 2026 slides (Moore 2026) and the seL4 roadmap, and by one concept page, the IOMMU. The page on drivers now says that an enabled IOMMU did not keep a malicious device out in the 2019 tests on macOS, FreeBSD and Linux, and that Windows mostly did not use it; the page on the kernel gives the roadmap's quarters for MCS on AArch64 (third quarter of 2027) and for the multikernel proof (third quarter of 2028); the page on CHERIoT notes that CHERI for RISC-V was "being standardised" in March 2026, without a ratification. New lexicon term: IOMMU.

## 2026-11-01 · Site

The wiki grew by three sources to 59: the LionsOS design paper (Heiser et al. 2025), the Verus paper (Lattuada et al. 2024) and the agentOS repository (Hubbard 2026), and by two pages on systems, agentOS and Verus. The pages on LionsOS, drivers and proof automation now say what the sources measure and where they stop: LionsOS is measured for throughput and mean times against Linux, with no worst-case latency; Verus's speed-up is that of list benchmarks. The lexicon has two new terms, agentOS and Verus, 54 in all.

## 2026-10-31 · Site

The wiki grew by 21 sources to 56, and by eight pages on concepts and systems: RISC-V and SiFive's boards, AI vulnerability discovery (DARPA's AI Cyber Challenge and Anthropic's Project Glasswing), information-flow control for agents (FIDES), proof automation for seL4, CHERIoT, KataOS and Cohesix. The pages on the broker, prompt injection, OpenTitan, seL4, the kernel and the real-time loops say what the new sources add or correct. The lexicon has three new terms, CHERIoT, KataOS and proof automation, 52 in all, and information-flow control now links to its wiki page. Wiki pages from the daily research run go live the same day, once a second agent's fact check is worked in and the build has passed; the build now rejects a pull request that brings anything into `wiki/` other than wiki pages.

## 2026-10-31 · Project

The boot demo builds seL4 17.0.0, released the day before. The preset `RISCV64_MCS_verified` is unchanged; the kernel grew from 58,300 to 58,428 bytes. 17.0.0 fixes, among other things, a missing instruction-cache flush that affected verified RISC-V configurations. Both videos, seL4's own boot chain and the zOS loader in front of it, are recorded again with the new kernel; the good image still reaches user space, the tampered one is still stopped.

## 2026-10-31 · Site

A lexicon gives every term in one line, A to Z, at [/lexicon/](lexicon/): 49 terms from the glossary and the wiki, each with links to the longer texts, G for the glossary and W for the wiki. The build collects it from the glossary's short lines and the wiki pages' front matter; nothing is written for it alone. An A to Z line above the footer and an entry at the end of the contents lead there. The list of changes shows the five newest; the rest of the history opens with one click. Code and links in the changelog are now shown as such.

## 2026-10-31 · Project

`THIRD-PARTY.md` lists everything the project uses from others: source, exact version, licence, and whether we pass it on. The seL4 kernel and ELF loader in the boot image are GPL-2.0; seL4's licence note keeps our own code, which only starts the image or runs on the kernel, outside the GPL. A release that contains GPL code carries the complete source of the exact seL4 commits and all licence texts as attachments; `loader/release.sh` assembles them. The boot image builds bit for bit the same in two directories on one machine; on other machines this is not yet checked.

## 2026-10-31 · Site

The loader video says on which board it runs: a SiFive HiFive Unleashed from 2018, the board seL4's MCS proof is for, simulated in QEMU.

## 2026-10-31 · Site

The page and the wiki load their icons under addresses that carry a version taken from the icons' content. Browsers keep favicons in a cache of their own and went on showing the old slashed zero, or a letter in its place; a changed icon now gets a new address and is fetched again.

## 2026-10-31 · Site

The loader video calls its second run what it stands for: a tampered image, one byte changed after it was built and hashed, instead of a flipped bit. A card says what the stored hash does not catch, an attacker who rewrites the hash as well, and that signing the image comes next. The labels read in plainer English.

## 2026-10-31 · Project

The boot screen names the project: "zOS" stays in the title bar, and below it "silent zero OS" in Inter Thin, close above the slogan. The bar and ring are gone from the screen. The glyphs now store only the pixels that are drawn, which made the existing type almost 600 bytes smaller and paid for the name; the loader is 7,809 bytes for QEMU's `virt` and 7,333 for its HiFive model, still just under 8 KB. The video of the loader starting seL4 shows the new screen.

## 2026-10-31-v0.17 · Paper

Section 3 gives the loader's current size: just under 8 KB instead of just under 9 KB, more than two thirds of it the renderer and its font data. The boot screen now draws the project's mark instead of setting a large wordmark in a font of its own; the figures are measured with GCC 15.2, 7,687 bytes for QEMU's `virt` machine and 7,211 bytes for its HiFive model.

## 2026-10-31 · Site

The header's First light line now links the video of the loader starting the official seL4 kernel: the image checks out and seL4 runs to user space, then the same image with one bit flipped is stopped (24 seconds). The source code is linked behind it. The separate line for the earlier video of seL4's own boot chain is gone; the wiki's bootloader page still lists that video.

## 2026-10-31 · Project

The zOS loader now boots the official seL4 kernel. On QEMU's model of the HiFive Unleashed, the platform of seL4's verified MCS configuration, the chain runs OpenSBI, the loader, its hash check, seL4's ELF loader, the kernel and a root task; the same image with one bit flipped is stopped before seL4's ELF loader. The model has no display, so the loader draws into memory and a recorder copies each picture out; `loader/recording/` holds a video of both runs. The boot screen shows the project's mark, a bar and a ring, in place of the large "zOS"; the title bar keeps "zOS". Drawing the mark instead of setting it in Inter Thin makes the renderer 745 bytes smaller. `assets/brand/` holds the round group icon and the brand sheet.

## 2026-10-30 · Project

The boot video can be rebuilt. `loader/sel4-demo/` fetches the official seL4 16.0.0 sources at fixed commits, builds the kernel with the unmodified preset `RISCV64_MCS_verified`, checks all 22 settings and the kernel's hash, boots it in QEMU and records the serial console. The video on the page is now this build: 58,300 bytes instead of the earlier build without MCS. The wiki's bootloader page says what it shows and what it does not.

## 2026-10-30 · Site

The header has a second line under First light: an unmodified seL4 16.0.0 release kernel boots to user space on RISC-V in QEMU, as a 41-second video of the serial console. The wiki's bootloader page lists it, and notes that the video shows seL4's own boot chain, not our loader, and that it is open whether the kernel was built in one of seL4's verified configurations for this platform.

## 2026-10-30 · Site

Every wiki page ends with two lists: Sources, everything the page rests on, and Related pages, every page it links to or that links to it. Before, the end of a page showed only the pages linking to it, so a source the page rested on could be missing there.

## 2026-10-30 · Site

The wiki is on the page, at [/wiki/](wiki/), in the page's own style: a catalogue in four groups (design, systems, concepts, sources), each page with its status (draft, LLM reviewed, human curated), its sources and the pages that link to it. A source page shows its topic first and its authors in the line below. The page links to the wiki from Get involved and the footer. The build renders the wiki with the page, and pull requests that change the wiki rebuild it.

## 2026-10-30 · Site

The newest PDF has a stable address, `silent-zero.pdf`, and downloads under that name; the version stays printed in the paper. The old address `zos-zero-os.pdf` still works, and every version keeps its own file in `versions/`.

## 2026-10-30 · Site

A new section after In brief, Get involved, says whom we are looking for and where to take part: Discussions, Issues and pull requests. The contents mark the section being read. The grey for meta text is darker and now meets WCAG AA contrast on white. The page has an icon, a slashed zero. The footer separates what the page is from its links: PDF, GitHub and the imprint. A downloaded PDF is named silent-zero and its version, no longer zos-zero-os.

## 2026-10-30 · Project

The wiki on the paper's sources now lives in this repository, in `wiki/`: 63 pages on the sources, the concepts, the systems and the parts of the design, each saying what is proven, tested or assumed and on which source that rests. Claude writes and reviews it; a page shows whether a person has also checked it. The page does not show the wiki yet.

## 2026-10-30 · Project

A minifix may go straight to `main` without a pull request: a typo, a broken link, formatting, an outdated path or name, as long as it changes no claim, no source and no behaviour and leaves the files the page is built from alone. For now only the repository's admins may push directly. Such commits start with `Minifix:`, and the history keeps every one of them. CONTRIBUTING.md states the rule.

## 2026-10-29 · Site

The header says more plainly what exists: a graphical loader that checks the kernel image and shows the result. The German text reads more naturally, and links in the header are no longer hyphenated.

## 2026-10-29 · Site

A link to the page now shows a preview in social media and chats: the header with its title, the name and the slogan.

## 2026-10-29 · Site

The header speaks five languages: English, German, French, Spanish and Italian. A selector at the top right switches it, and the lines flip like a split-flap board. On a first visit from a browser set to one of the four, the header starts in English and flips into that language after two seconds; the choice is remembered. The paper stays in English. Without JavaScript the header stays in English.

## 2026-10-26 · Project

The repository is now called silent-zero. Links to the old name forward to it.

## 2026-10-26-v0.16 · Paper

The project has its name: Silent Zero. zOS was the working title up to v0.15. Section 1 explains the name: zero means starting from nothing and adding only what cannot be left out, silent means that nothing runs that is not needed. The prologue opens with a motto, Never trust an OS you can't verify, after the line the Macintosh spoke about IBM's mainframes at its launch in 1984.

## 2026-10-26 · Site

Phones and tablets have no hover, so a tap on a term went straight to the glossary. Now a tap opens the term's meaning in a popover anchored to it; a second tap, or a tap elsewhere, closes it, and its footer links to the glossary entry.

## 2026-10-26-v0.15 · Paper

The text now explains each glossary term where a reader first meets it. MCS, MCP and WCET are spelled out at their first use; real time, functional correctness, capabilities, the IOMMU, RISC-V, Microkit, the safety controller, timing side channels and information-flow control get a short explanation in the body. No claim, figure or source changed.

## 2026-10-26 · Project

The paper explains a term where a reader first meets it: an abbreviation is spelled out at its first use, and every other glossary term gets a short explanation at its first use in the body. CONTRIBUTING.md states the rule, and paper/tools/glossary_check.py checks it.

## 2026-10-26 · Site

The page moves to its own address, silentzero.ooo.

## 2026-10-25 · Project

CONTRIBUTING.md gains rules for sentences: say first what a sentence is about, bring the verb early, and rewrite a section from its facts instead of patching it. Two scripts in paper/tools measure a draft for machine prose.

## 2026-10-25 · Project

Every pull request that touches the paper or the changelog now rebuilds this page by itself, so a quick fix in GitHub's web editor no longer leaves it out of date. CONTRIBUTING.md says which changes need a second pair of eyes before they are merged.

## 2026-10-25-v0.14 · Paper

The whole text reviewed and partially reworded to sound more natural. Colon reveals fell from 66 to 9, contrasts of the form "X, not Y" from 17 to 3, and most paragraphs no longer end on an aphorism. No claim, figure or source changed; In brief and the opening lines of the prologue stay as they were.

## 2026-10-25-v0.13 · Paper

Section 6 names three more limits. zOS can make weapons more reliable too; the authors state where they stand, as a declaration next to what is proven, tested or assumed. Small does not mean frugal: most of an agent's energy goes into its model, so no saving is claimed before it is measured. And the doubts that are the authors' own: whether AI can supply the work between the parts, whether people stay, whether there will be money. Section 2.3 says why the project is attempted now.

## 2026-10-24-v0.12 · Paper

In brief: half a page before the abstract for readers who want to know in a minute what this is about. The problem, the principle (we do not trust the agent, so authority and safety move beneath it), the building blocks that exist, where it can fail and what we need now.

## 2026-10-24 · Project

The list of changes covers the whole public project: the paper, this page and the repository. Its source is CHANGELOG.md. CONTRIBUTING.md describes how we work: branches and pull requests, paper versions, what goes into the changelog, how claims are sourced.

## 2026-10-24 · Site

On phones and tablets, a menu button at the top left opens the contents as a panel. The contents, here and on wide screens, lead with a link back to the top.

## 2026-10-23-v0.11 · Paper

A glossary of 38 terms in five groups, each explained in plain words and with its role in zOS: as an appendix in the PDF and on this page, where the first use of a term in each section shows its meaning.

## 2026-10-23-v0.10 · Paper

Revision after checking every cited claim against its source. The first robot is a demonstrator before zOS 0.01, which runs on RISC-V: on the Raspberry Pi 4, MCS is not verified, no WCET bound is possible and the Linux island joins the trusted base. Provable timing named as a goal. Updated: OpenTitan in production, seL4 WCET being rebuilt on RISC-V, fence.t on a second core, multikernel verification. New: the trusted path for approvals as an open seam, EU machinery law from 2027, ELISA. Corrected: agentOS, LionsOS, Felt et al., the cost of seL4.

## 2026-10-23-v0.9 · Paper

The name is marked as a working title: zOS gets a name of its own before its first release.

## 2026-10-23-v0.8 · Paper

Section 1 opens with the motivation for everything else: Don't trust the agent. Verify the system. The agent is treated as a Byzantine component; the size of the system follows from the reference monitor's oldest requirement, to be small enough to be analysed and tested.

## 2026-10-23-v0.7 · Paper

The abstract states the thesis up front: zOS does not try to make AI trustworthy, it stays safe although the agent is not. Section 5 adds AgenticOS and Agent libOS as designs for the broker's job and the first verified LionsOS driver. He et al. cited in its OSDI '26 version.

## 2026-10-23-v0.6 · Project

Text and figures are licensed under CC BY 4.0.

## 2026-10-20-v0.5 · Paper

The bootloader paragraph says what the first prototype does: one fixed rule; the first screen drawn by the loader, because nothing else could report a failed check; its size counted as trusted base.

## 2026-10-20-v0.4 · Paper

The slogan becomes the subtitle: Bare minimum. Verified. Real-time. An OS for the AI era. The authors are named on the paper.

## 2026-10-20-v0.3 · Paper

pib as a possible first robot. The driver island, the seams on critical paths and the dependency on seL4 dates made explicit. Anthropic's vulnerability figures qualified as self-reported.

## 2026-10-20-v0.2 · Paper

Revision after the first external review: a first use case; two questions per part instead of three trust classes; firmware above the kernel; what has to be built and who else is building it; the hardened-Linux alternative; reviews described as AI-assisted; every roadmap station labelled demonstration, test or proof. New figures.

## 2026-10-19-v0.1 · Paper

First publication.
