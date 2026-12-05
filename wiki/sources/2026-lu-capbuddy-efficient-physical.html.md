# CapBuddy, physical memory management on a capability microkernel

> CapBuddy: a user-level buddy allocator on the seL4 library OS, 20 to 54.5 times faster than seL4’s own. measurement, partly read.

Source · Lu et al. 2026 · LLM reviewed · updated 2026-12-05 · https://silentzero.ooo/wiki/sources/2026-lu-capbuddy-efficient-physical.html

Zhuang Lu, Guangtao Zhu, Shijun Zhao, Qianying Zhang, Lixin Chen, Zekun Xu, Wu Luo and Rui Hou (Institute of Information Engineering, Chinese Academy of Sciences; UNSW Sydney; Capital Normal University). "CapBuddy: Efficient Physical Memory Management for Capability-based Resource-controlling Microkernel", arXiv 2611.13036v1 [cs.OS], 9 November 2026; the arXiv page lists it as accepted to ACM Transactions on Architecture and Code Optimization, the PDF reads "manuscript submitted to ACM". [arXiv](https://arxiv.org/abs/2611.13036). Read in part: the abstract, introduction, background, the analysis of the allocator, the design outline and the opening of the evaluation (single-page and batch latencies); the later evaluation, the application benchmarks and the appendix were skimmed, and no claim below rests on them.

## What it shows

- **The problem (§1, §3).** On [seL4](https://silentzero.ooo/wiki/systems/sel4.html.md), the canonical user-level buddy allocator of the seL4 library OS is 101.8 times slower than its counterparts in other library operating systems (Unikraft is the example named) and 33.4 times slower than Linux's; the introduction does not name the metric, and §3.1 points to Figure 4, a single-page comparison. A simulated capability layer (a simplified derivation tree, user-level bookkeeping, capability invocations as function calls) added to Linux's buddy system made that one 2.3 times slower on single-page allocation (§1, §3.2). The authors trace the cost to the capability system's checks and kernel entries on the critical path of each request (§3.1): in the worst case, where no smaller untyped object is free, a 4 MB untyped object is split ten times and retyped once into a 4 KB frame; the average cost of one retype call is 1,396 cycles on a Cortex-A53 at 1.4 GHz and the split operations take 16,625 cycles in all, a total the paper does not reconcile with ten calls at the average (§3.1).
- **The design (§1, §4, §5).** CapBuddy splits the allocator in two. A front end keeps block state at user level and serves requests from a pool of virtual blocks; a back end materialises the capabilities (untyped objects, frames) offline and refills the pool, so capability bookkeeping leaves the critical path. Three variants: Standard (bitmaps and a red-black tree in place of Linux's linked lists), Stripped (a streamlined Standard) and Linux Style (metadata kept as in Linux's buddy system) (§5).
- **Results (§6, Raspberry Pi 3B+, quad Cortex-A53, 1 GB).** The three variants are 8.9, 16.8 and 20.0 times faster than the seL4 allocator on single-page allocation, and 45.6, 54.5 and 50.0 times faster on single-page deallocation (the abstract's "20 to 54.5 times" is narrower than these figures, which start at 8.9). On single-page allocation the best variant (Linux Style, 860 to 870 cycles) is still 40.1% slower than native Linux; on single-page deallocation the best (Stripped, 760 to 765 cycles) is slower than Linux's 469 to 530, with no percentage given; the authors attribute the gap mainly to the compatibility layer of the library OS (about 330 cycles). In batch deallocation CapBuddy-Stripped beats Linux 11.5 times on average, while Linux Style shows a wide spread (808 to 23,189 cycles). The refill daemon on the same core cut CoreMark throughput by 3.1% in a burst test (Table 4).

## How

A prototype on the seL4 library OS with musl libc, compared with Linux 6.12.48 under BusyBox, the seL4 allocator and Unikraft's (§6). Latencies are in CPU cycles, single board.

## Limits

- The measurements are on one board, a Raspberry Pi 3B+ with Cortex-A53 cores, the daemon test shares a core with the benchmark.
- In the part read the paper gives no formal security argument; it says that moving memory management to user level confines threats to user-level components (§1), and it reports no proof and no timing bound.
- Its refill daemon adds work on the same core, and the part read measures only the CoreMark effect above. The part read gives medians and means; the burst evaluation, which the page did not read in full, reports P95, P99 and maximum latencies, and the abstract stresses the median. Our reading: a real-time use would need a bound on the worst case.

A careful reader adds that the library OS sits above the kernel and is not covered by the kernel's proofs; the paper's own claim is only that threats are confined to user level.

## Against the wiki

- [seL4](https://silentzero.ooo/wiki/systems/sel4.html.md): **extends** the "Performance" section from IPC to memory allocation: the cost of the capability system is paid on the critical path of a user-level allocator, and a design can move it off.
- [LionsOS](https://silentzero.ooo/wiki/systems/lionsos.html.md): **related**. The paper says LionsOS and Genode avoid dynamic allocation by draining memory at start-up (§1); this agrees with the static design on that page and is the paper's description, not a LionsOS statement.
- [WCET analysis](https://silentzero.ooo/wiki/concepts/wcet-analysis.html.md): **related**, no change. Offline capability work shifts cost from the request path to a daemon; the paper reports no worst case.

## For Silent Zero

- [The static system](https://silentzero.ooo/wiki/design/static-system.html.md): **supports** (our reading). Silent Zero's memory is fixed at boot, so the dynamic-allocation cost does not arise; the paper explains what a dynamic design would pay and what it takes to bring it down.
- [The kernel](https://silentzero.ooo/wiki/design/kernel.html.md), [Drivers](https://silentzero.ooo/wiki/design/drivers.html.md): **no change of state**.

## Related pages

- [Drivers](https://silentzero.ooo/wiki/design/drivers.html.md)
- [The kernel](https://silentzero.ooo/wiki/design/kernel.html.md)
- [The static system](https://silentzero.ooo/wiki/design/static-system.html.md)
- [WCET analysis](https://silentzero.ooo/wiki/concepts/wcet-analysis.html.md)
- [LionsOS](https://silentzero.ooo/wiki/systems/lionsos.html.md)
- [seL4](https://silentzero.ooo/wiki/systems/sel4.html.md)
