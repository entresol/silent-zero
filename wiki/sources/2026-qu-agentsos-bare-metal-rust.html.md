# AgentsOS

> AgentsOS: a 173K-line Rust x86-64 kernel for many agents; memory and CPU measured against Linux CLIs, no attack test. measurement, partly read.

Source · Qu 2026 · LLM reviewed · updated 2026-12-12 · https://silentzero.ooo/wiki/sources/2026-qu-agentsos-bare-metal-rust.html

Huanyu Qu, Weihao Zhang, Yitong Zhou, Lukai Li, Songchen Ma (University of Macau, Hong Kong University of Science and Technology and others), "AgentsOS: A Bare-Metal Rust OS Kernel for Multi-Agent Systems", arXiv 2612.15688v1 [cs.OS], 9 December 2026. Preprint, no venue named. [arXiv](https://arxiv.org/abs/2612.15688). Read in part: the abstract, the introduction, the implementation (§7), the experimental set-up and headline results (§8) and the discussion on scope (§9); the design sections on streams and environments (§4 to §6), the appendices and most single benchmarks were skimmed.

## What it shows

- **The design (abstract, §1).** A kernel rebuilt around agents rather than programs. Long-lived agents and short activities coordinate through a kernel-wide subscription index, so idle agents hold no execution resources. "Live program streams" splice assembly-level fragments an agent has just generated into native execution. Runtime-composed environments bind a task's memory regions and callable interfaces without a restart.
- **Safety of generated code (§5, implementation).** Fragments use a stream instruction set built on x86-64 assembly; control flow is limited to direct local branches and a few explicit exit and call instructions routed through a table. A single verification and translation pass checks each instruction, and the translator inserts software fault isolation bounds checks for dynamic offsets; installation takes microseconds. This is a check of the instructions of one fragment, not a proof about the kernel.
- **Implementation (§7).** From scratch in 173K lines of Rust, boots on multicore x86-64 under QEMU and KVM through UEFI and drives virtio network and block devices. In the authors' own code, everything outside a 17.7K-line base layer (boot, interrupts, paging, stack switching, execution transitions) compiles with `forbid(unsafe_code)`; the external `no_std` crates for networking, TLS and cryptography are listed separately and the source does not say how much `unsafe` they hold. Unmodified Linux binaries run in a ring-3 compatibility domain with hardware page tables, which implements 125 x86-64 Linux system calls.
- **Measurements (abstract, §8).** Across 128-way Terminal-Bench tasks, with a stubbed model of fixed latency, the kernel cuts peak memory by 3.4 to 9.9 times and CPU by 1.7 to 5.4 times against Codex and Claude Code run on Linux. With no model delay the median task time is 8.6 s against 11.0 s for default Codex and 21.3 s for default Claude Code (§8.2); it is fastest on a little over half of the common tasks, not on all. Replaying a production trace scaled to 10,000 agents, it holds them in 643 MB and uses 9.5 to 10.6 times less CPU than a same-specification Linux asyncio virtual machine.

## How

Measured in QEMU and KVM guests on one Intel Core Ultra 9 host, with a deterministic model stub (zero delay or fixed latency), a replayed trace server, and a live validation against a hosted model, DeepSeek deepseek-v4-pro (§8.1). Baselines are Codex and Claude Code in bubblewrap with and without a resident Python interpreter, a Node-based harness and Linux asyncio. The authors say they built AgentsOS with the help of coding agents (§7).

## Limits

The authors state these (§8.2, §9).

- It is meant for a single user or a cooperating team on one machine. The authors justify software checks on streams and capability-style binding tables as containing "bugs, stray writes, infinite loops, and unintended access" without the cost of hardware privilege switches; hostile tenants and hardware side channels are out of scope.
- Who may change shared kernel services, and how to test such changes before rollout, is open work.
- On a few heavy ELF binaries it is slower than some baselines; on one compute-heavy task it trails Codex while staying ahead of Claude Code.

A careful reader adds the following (inference). The paper measures speed and memory, not security: it reports no attack test and no formal proof (the "verified" translator is a check of one fragment's instructions), and its isolation rests on the Rust type system, a fragment verifier and ring-3 page tables for Linux binaries. The source says nothing about real-time guarantees. Preprint without stated review.

## Against the wiki

- [Agent operating systems](https://silentzero.ooo/wiki/concepts/agent-operating-systems.html.md): **extends** with a performance-first kernel of its own. Our reading: unlike most designs on that page, its aim is throughput, not an authority limit.
- [Memory-safe code](https://silentzero.ooo/wiki/concepts/memory-safe-code.html.md): **extends**. Like safeL4, it relies on the language for isolation of most code, with unsafe code confined to a base layer; unlike it, the paper does not describe its isolation as a security guarantee against hostile agents.

## For Silent Zero

- [The broker](https://silentzero.ooo/wiki/design/broker.html.md): **no bearing**; there is no authority-brokering component.
- [The kernel](https://silentzero.ooo/wiki/design/kernel.html.md): **no bearing**. A rival design in the sense that it moves the agent's runtime into the kernel; our reading is that this widens the trusted base, where Silent Zero keeps it small.

## Related pages

- [The broker](https://silentzero.ooo/wiki/design/broker.html.md)
- [The kernel](https://silentzero.ooo/wiki/design/kernel.html.md)
- [Agent operating systems](https://silentzero.ooo/wiki/concepts/agent-operating-systems.html.md)
- [Memory-safe code](https://silentzero.ooo/wiki/concepts/memory-safe-code.html.md)
