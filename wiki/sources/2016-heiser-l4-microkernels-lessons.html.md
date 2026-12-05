# L4 Microkernels, the Lessons from 20 Years

> Twenty years of L4 kernels by two seL4 authors: what stayed (minimality, fast IPC, user-level drivers), what went, IPC cycles per kernel, verification’s effect; time still unresolved in 2016. survey, full text.

Source · Heiser and Elphinstone 2016 · LLM reviewed · updated 2026-12-03 · https://silentzero.ooo/wiki/sources/2016-heiser-l4-microkernels-lessons.html

Gernot Heiser and Kevin Elphinstone (NICTA and UNSW Sydney), "L4 Microkernels: The Lessons from 20 Years of Research and Deployment", ACM Transactions on Computer Systems 34(1), Article 1, April 2016, 29 pages. The pool holds the authors' version, which says it was posted for personal use. I read the whole article, the two tables of sizes and costs and the summary table, and used the reference list only to identify cited work.

## What it shows

- **The starting point.** Around 1993 Liedtke showed that microkernel IPC could be "a factor 10–20 faster than contemporary microkernels" (§1). The typical one-way message had cost around 100 µs, which had led to moving services back into kernels (§1). Table I lists the original kernel at 250 cycles, 5 µs, on a 486 at 50 MHz in 1993.
- **The family.** L4 grew out of L3, an operating system built at GMD in the mid-1980s that already had user-mode drivers (§2.1). What the 1993 paper called "L3" was "actually an interim version of a radical redesign"; the name L4 first appeared with the V2 ABI in circulation from 1995 (§2.1). The original L4 was written in assembler. Figure 1 shows the family tree up to seL4, which the authors wrote from scratch because they judged verification infeasible for a code base not designed for it (§2.1).
- **Deployment, as the authors state it.** Fiasco was the first L4 kernel with significant commercial use, estimated at up to 100,000 shipments. L4-embedded went into Qualcomm's wireless-modem firmware and, citing Apple's iOS security guide of 2015, runs on the security processor of all recent Apple iOS devices; footnote 2 cites a January 2012 press release of Open Kernel Labs for a total "in the billions". PikeOS, a commercial clone of the V2 interface by Sysgo, is "certified for use in safety-critical avionics and deployed in aircraft and trains", with Sysgo's press releases as the cited source (§2.1).
- **What stayed.** Minimality, generality and a strong focus on IPC performance (abstract, §6). The minimality principle: a concept is tolerated in the kernel only if moving it out would prevent the system's required functionality (§3.1). The kernel has stayed about the same size: Table II gives 6.4 kSLOC for the original, and 10.2 kSLOC for seL4 on ARMv6 (9.7 of C and 0.5 of assembler). Verification was a "particular strong motivation", since "even 9,000 SLOC pushed the limits" (§3.1). IPC latency in cycles is "essentially unchanged" across ISAs, as far as such comparisons are valid (§6).
- **What went.** Table IV summarises the fates. Abandoned or replaced: long IPC, IPC timeouts in seL4, clans and chiefs, hierarchical process management, recursive address spaces in seL4, thread IDs as IPC targets (now endpoints with badged capabilities), virtual TCB addressing, lazy scheduling (replaced by Benno scheduling), assembler for speed, C++ as the implementation language of L4 kernels. Kept: synchronous IPC (OKL4 differs), user-level drivers, a mostly non-preemptible kernel with preemption points. New: notifications (§3.2, §3.4, §4).
- **Drivers.** User-level drivers are "still a hallmark of all L4 kernels"; in a modern L4 kernel a timer driver and an interrupt-controller driver typically stay in the kernel (§3.3). IOMMUs were "one really significant architectural advance": before them, drivers for DMA devices had to be trusted or controlled by paravirtualisation (§5.3). The authors add, where they note that user-level drivers are now mainstream on Linux, Windows and macOS despite higher overheads than on L4, that only a tiny fraction of devices are performance critical (§3.3).
- **Resources and time.** In seL4 all kernel memory is subject to capabilities, except a fixed amount used at boot; the authors call this "seL4's main contribution to OS design" (§3.4.3). Unused memory is an object type, Untyped, and all other objects are created from it. Property 5, that all operations run or are preemptible in "short" time, supports bounded latencies. Revocation is the one long-running operation and has preemption points (§3.4.3). Lazy scheduling was replaced by Benno scheduling because the scheduler's run time under lazy scheduling was only bounded by the number of threads, found while analysing WCET (§4.2). CPU time remains unresolved: all L4 kernels have a fixed scheduling policy, the "last major holdout of policy in the kernel", and the authors cite work in progress on a parameterised scheduler (§3.4.4, §6; Lyons and Heiser 2014 as cited).
- **IPC speed in C.** seL4 tolerated at most a 10% IPC degradation against the fastest kernels on the same architecture. The achieved 188 cycles one-way on an ARM11 is "about 10% better" than the fastest IPC the authors had measured on any other kernel on that hardware (§4.7). Table I adds seL4 at 301 cycles (0.09 µs) on a Haswell Core i7 and 316 cycles (0.32 µs) on a Cortex A9, both 2013.
- **Virtualisation.** The seL4 virtual-machine monitor is about 20,000 SLOC, beside 9,000 for the kernel, and runs deprivileged, one instance per virtual machine (§5.1).
- **Multicore.** For verification the authors keep concurrency out of the kernel. They name a big kernel lock or a multikernel as the options, argue that a big lock is not as silly as it seems for short system calls on a few cores sharing a last-level cache (citing Peters et al. 2015), and describe a clustered multikernel they are exploring. With it the formal guarantees "no longer cover the entire system", only the individual kernel clusters; they "make no strong claims" and list the multicore approach as unresolved (§5.2).
- **Verification's effect.** It "prohibited or discouraged" a list of features (pluggable schedulers, nested exceptions, non-standard calling conventions, assembly, concurrency) and, in the authors' view, led to cleaner designs. They report the proof effort for an evolving kernel scaled with the effort of evolving the code (citing Klein et al. 2014) and judge verification to have "no significant drawbacks", the summary line of §5.4; the one drawback they name is a ban on passing references to automatic variables (§5.4).

## How

A retrospective over about twenty years of L4 kernels by two of the people who built seL4. The method is comparison and argument from the cited work and the authors' own experience. Two tables carry the numbers. Table I gives one-way IPC in cycles for twelve pairs of kernel and processor, from earlier papers and, for seL4, measurements by a colleague named in the text; the text gives no per-row provenance (our reading: most rows are taken from earlier work). Table II gives source lines, and the authors thank a colleague for extracting the counts for the original L4. The footnotes mark some Table I figures as higher than those first published, which came from incomplete kernels.

## Limits

- The authors say that cross-architecture comparisons of IPC cost have limited validity (§6), that a few Table I figures are higher than first published for incomplete kernels (Table I, note a), and that seL4's line count is inflated by a "blind" translation from Haskell and generated accessors (§3.1, footnote 5). Several results are marked as exploratory: multicore, kernel memory management and time.
- The authors built seL4, and the verdicts on verification ("no significant drawbacks") and on seL4's speed are theirs. The text gives no independent measurement.
- The deployment figures are estimates or press releases (Fiasco "estimated shipments", billions from a vendor release, certification from Sysgo's releases); the article gives no certificate and no scope for PikeOS.
- A careful reader adds: the article is from April 2016. It predates seL4's mixed-criticality extensions, the RISC-V and 64-bit proofs, and the WCET work that later stopped; it names time as unresolved. It says nothing about IOMMU verification or about attacks that work although an IOMMU is on.
- The article gives "a few thousand installations" for L3 (§2.1, citing a different Liedtke paper of 1993). [Improving IPC by Kernel Design](https://silentzero.ooo/wiki/sources/1993-liedtke-improving-ipc-kernel.html.md) reports about 500 systems shipped in four years (§3 there). The two cover different periods; this page does not reconcile them.

## Against the wiki

- [Improving IPC by Kernel Design](https://silentzero.ooo/wiki/sources/1993-liedtke-improving-ipc-kernel.html.md): **confirms and extends.** The factor 10 to 20 is stated here (§1), and the 250 cycles and 5 µs on the 486 at 50 MHz are in Table I. It also explains the "L3" of that paper (§2.1). That page's pending note on the attribution is resolved by this source.
- [seL4](https://silentzero.ooo/wiki/systems/sel4.html.md): **extends** with the L4 family, the design history and the 2013 IPC cycle counts; the 986-cycle round trip there is a different measure (Skylake, round trip) and the two are not compared. The line count of about 10,000 agrees with Table II.
- [seL4, Formal Verification of an OS Kernel](https://silentzero.ooo/wiki/sources/2009-klein-sel4-formal-verification.html.md): **extends.** That paper reports 224 cycles for a one-way IPC on an ARM1136 at 532 MHz, against 206 for OKL4's assembler path (§5.1 there); this one gives 188 cycles on an ARM11 for later seL4 (§4.7, Table I), where it cites Blackham and Heiser 2012 for the hand-crafted fast path.
- [Drivers](https://silentzero.ooo/wiki/design/drivers.html.md) and [IOMMU](https://silentzero.ooo/wiki/concepts/iommu.html.md): **extend** with the kernel-side view: user-level drivers and the IOMMU as what made DMA devices safe to drive from user mode (§3.3, §5.3).
- [WCET analysis](https://silentzero.ooo/wiki/concepts/wcet-analysis.html.md): **extends** with the origin of Benno scheduling and preemption points as WCET-driven choices (§4.2, §4.4).
- [Mixed criticality](https://silentzero.ooo/wiki/concepts/mixed-criticality.html.md): **extends** with the state of 2016: CPU time as the unresolved concept.
- [PikeOS](https://silentzero.ooo/wiki/systems/pikeos.html.md): the article adds an origin (a V2-interface clone) and a 2016 claim of avionics and rail deployment; it does not confirm any current certificate.
- [Trustworthy Systems R&D update](https://silentzero.ooo/wiki/sources/2026-heiser-trustworthy-systems-update.html.md): its slides revisit a 2015 comparison of a big kernel lock and a multikernel; this article cites a paper of 2015 for low lock contention (§5.2). Our reading: they may be the same work, which neither page establishes.
- [the Tanenbaum–Torvalds debate](https://silentzero.ooo/wiki/sources/1999-dibona-open-sources-voices.html.md): Tanenbaum's 1992 claim that microkernel systems can be as fast as monolithic ones meets here the authors' account that IPC cost stood at about 100 µs in the early 1990s and was seen as a structural problem (§1). Footnote 8 of this article notes that MINIX also had user-level drivers, citing Tanenbaum 2016, which the pool does not hold.

## For Silent Zero

- [The kernel](https://silentzero.ooo/wiki/design/kernel.html.md): no change of state. The article is the history behind the proofs the page lists and a source for the reasons verification shaped the kernel. It is the authors' own account.
- [Drivers](https://silentzero.ooo/wiki/design/drivers.html.md): supports the design choice of user-mode drivers as long-standing in the L4 line; it states no proof.
- [The static system](https://silentzero.ooo/wiki/design/static-system.html.md): no change.
- Our reading: the multicore passage (§5.2) fits the verified scope the pages give today (single core), and its caution matches the unresolved multicore proof listed in [The kernel](https://silentzero.ooo/wiki/design/kernel.html.md); the article's date means it cannot say what the group has proved since.

## Related pages

- [seL4](https://silentzero.ooo/wiki/systems/sel4.html.md)
- [Improving IPC by Kernel Design](https://silentzero.ooo/wiki/sources/1993-liedtke-improving-ipc-kernel.html.md)
- [seL4, Formal Verification of an OS Kernel](https://silentzero.ooo/wiki/sources/2009-klein-sel4-formal-verification.html.md)
- [PikeOS](https://silentzero.ooo/wiki/systems/pikeos.html.md)
- [IOMMU](https://silentzero.ooo/wiki/concepts/iommu.html.md)
- [Mixed criticality](https://silentzero.ooo/wiki/concepts/mixed-criticality.html.md)

## Related pages

- [Drivers](https://silentzero.ooo/wiki/design/drivers.html.md)
- [The kernel](https://silentzero.ooo/wiki/design/kernel.html.md)
- [The static system](https://silentzero.ooo/wiki/design/static-system.html.md)
- [IOMMU](https://silentzero.ooo/wiki/concepts/iommu.html.md)
- [Mixed criticality](https://silentzero.ooo/wiki/concepts/mixed-criticality.html.md)
- [WCET analysis](https://silentzero.ooo/wiki/concepts/wcet-analysis.html.md)
- [PikeOS](https://silentzero.ooo/wiki/systems/pikeos.html.md)
- [seL4](https://silentzero.ooo/wiki/systems/sel4.html.md)
- [Apple: the XNU kernel source, README](https://silentzero.ooo/wiki/sources/nd-apple-xnu-kernel-source.html.md)
- [Improving IPC by Kernel Design](https://silentzero.ooo/wiki/sources/1993-liedtke-improving-ipc-kernel.html.md)
- [seL4, Formal Verification of an OS Kernel](https://silentzero.ooo/wiki/sources/2009-klein-sel4-formal-verification.html.md)
- [the Tanenbaum–Torvalds debate](https://silentzero.ooo/wiki/sources/1999-dibona-open-sources-voices.html.md)
- [Trustworthy Systems R&D update](https://silentzero.ooo/wiki/sources/2026-heiser-trustworthy-systems-update.html.md)
