# the pull request that enabled PREEMPT_RT in mainline Linux

> The pull request that enabled PREEMPT_RT in mainline Linux 6.12 “after twenty years of development”. report, full text.

Source · Gleixner 2024 · LLM reviewed · updated 2026-12-25 · https://silentzero.ooo/wiki/sources/2024-gleixner-git-pull-sched.html

Thomas Gleixner, [`[GIT pull] sched/rt for v6.12-rc1`](https://lists.openwall.net/linux-kernel/2024/09/20/15), sent to Linus Torvalds and the Linux kernel mailing list on 20 September 2024 at 02:39 (UTC+2), read in the list archive at openwall.net. The canonical copy on lore.kernel.org sits behind a bot check and was not read. Torvalds' merge commit, `baeb9a7d8b60` in his tree, was read in the [GitHub mirror](https://github.com/torvalds/linux/commit/baeb9a7d8b60b021d907127509c44507539c15e5); it is saved with this source and has no pool entry of its own.

## What it shows

- **The statement.** "After twenty years of development we finally reached the point to enable PREEMPT_RT support in the mainline kernel." All prerequisites are merged, so the pull request enables it on the supported architectures, ARM64, RISC-V and x86 in its 32- and 64-bit forms.
- **The size of the last step.** The pull request carries three commits by Sebastian Andrzej Siewior, one per architecture ("Allow to enable PREEMPT_RT"). Together they change three files by one line each: every architecture's Kconfig gains `select ARCH_SUPPORTS_RT`.
- **The merge.** Torvalds merged the tag `sched-rt-2024-09-17` on 20 September 2024 at 04:04 UTC; the merge message quotes the pull request's text (merge commit, GitHub mirror).

## How

A maintainer's pull request with its diff. It describes the change and claims nothing about latency.

## Limits

The pull request shows the final switch, not the work behind it. The two decades of changes that it calls prerequisites lie in earlier merges and are not listed here; [the real realtime preemption end game](https://silentzero.ooo/wiki/sources/2023-corbet-real-realtime-preemption.html.md) reports on `printk()`, which Gleixner called the last big problem in 2023. A careful reader adds that "supported architectures" means the three named in 2024; the source says nothing about other architectures, and nothing about which kernel configuration options PREEMPT_RT then needs.

## Against the wiki

- [PREEMPT_RT](https://silentzero.ooo/wiki/systems/preempt-rt.html.md): extends it with a date. The page describes PREEMPT_RT from the kernel documentation of late 2026; this source gives the point at which it became part of mainline Linux, September 2024, for ARM64, RISC-V and x86.
- [Linux kernel documentation: real-time preemption](https://silentzero.ooo/wiki/sources/nd-linux-real-time-preemption.html.md): consistent. The documentation describes the mechanism; the pull request only switches it on and adds no bound.
- [Real time](https://silentzero.ooo/wiki/concepts/real-time.html.md): the twenty years make the Linux case of [misconceptions about real-time computing](https://silentzero.ooo/wiki/sources/1988-stankovic-misconceptions-real-time.html.md)'s warning that time cannot be added as an afterthought. Our reading; neither source draws the link.

## For Silent Zero

Section 6 of the paper says Linux supports real time with PREEMPT_RT, citing the kernel documentation. This source confirms that the support is in the mainline kernel since September 2024 for three architectures, RISC-V among them. It gives no worst-case latency, so the comparison in Section 6 stays as it is. Since version 2026-12-25-v0.20 the paper cites the pull request in Section 4 for the twenty years of development. No `design/` page changes state.

## Related pages

- [Real time](https://silentzero.ooo/wiki/concepts/real-time.html.md)
- [PREEMPT_RT](https://silentzero.ooo/wiki/systems/preempt-rt.html.md)
- [Linux kernel documentation: real-time preemption](https://silentzero.ooo/wiki/sources/nd-linux-real-time-preemption.html.md)
- [misconceptions about real-time computing](https://silentzero.ooo/wiki/sources/1988-stankovic-misconceptions-real-time.html.md)
- [the real realtime preemption end game](https://silentzero.ooo/wiki/sources/2023-corbet-real-realtime-preemption.html.md)
