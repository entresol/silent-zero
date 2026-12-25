# the real realtime preemption end game

> LWN on the end game of real-time Linux: twenty years, much of the core kernel rewritten, printk() the last holdout. report, full text.

Source · Corbet 2023 · LLM reviewed · updated 2026-12-25 · https://silentzero.ooo/wiki/sources/2023-corbet-real-realtime-preemption.html

Jonathan Corbet, [The real realtime preemption end game](https://lwn.net/Articles/951337/), LWN.net, 16 November 2023. A report of Thomas Gleixner's session at the 2023 Linux Plumbers Conference, saved on 25 December 2026. The article was read in full; the reader comments below it were not used.

## What it shows

- **A long road.** Realtime support for Linux first appears in LWN in 2004. For much of the time since, only a little more work seemed to be needed; LWN ran the headline "the realtime preemption endgame" in 2009. Gleixner said the project had run for nearly 20 years, and for him closer to 25, since he started on real-time Linux in 1999.
- **What the work is for.** Realtime preemption is to let the highest-priority process always be able to run with a minimum (and predictable) delay, in the article's words. To that end it makes the kernel preemptible in as many situations as possible and keeps the exceptions tightly limited.
- **What it cost.** The work has rewritten much of the core kernel over the years, with benefits well beyond real time, according to the article. In 2023 one large problem remained, `printk()`, the function through which the kernel writes to its consoles and logs.
- **The last holdout.** `printk()` can be called from any context, including non-maskable interrupt handlers and other `printk()` calls, and must work even while the system crashes. It was fully synchronous, so a call returned only after the message had reached every console; that waiting adds latency. The realtime tree had long moved console output into separate threads, code that the report of Gleixner's talk calls "a bunch of hacks" and no real solution. Serious work on `printk()` had run since 2018, with about 300 patches merged or waiting in linux-next and three final patch sets in progress. John Ogness said 76 console drivers needed fixing; the handover code had been changed so that drivers could be fixed one at a time.
- **The expectation in 2023.** Gleixner hoped the rest of the realtime code would be in mainline before the project's 20th anniversary late in 2024, and declined to predict when the `printk()` work would be done. He gave a qualified yes when asked whether he would push the rest of the realtime code in the same merge window as `printk()`.

## How

A journalist's account of a conference session and its discussion, with the speakers' statements paraphrased and a few short quotations.

## Limits

The account reports what the speakers said and does not check it. It covers `printk()` and does not describe the rest of the realtime code. Our reading: the article explains why the last step took long, not why each earlier step did; the history before 2023 appears here only in summary.

## Against the wiki

- [PREEMPT_RT](https://silentzero.ooo/wiki/systems/preempt-rt.html.md): extends it with the history. The page gives the state of late 2026; this article tells how the work reached it, and [the pull request that enabled PREEMPT_RT in mainline Linux](https://silentzero.ooo/wiki/sources/2024-gleixner-git-pull-sched.html.md) gives the end, September 2024.
- [Linux kernel documentation: real-time preemption](https://silentzero.ooo/wiki/sources/nd-linux-real-time-preemption.html.md): consistent. The documentation aims at a shorter delay before a high-priority task runs, which matches the article's "minimum (and predictable) delay"; neither gives a bound.
- [Real-time loops](https://silentzero.ooo/wiki/design/real-time-loops.html.md) and [WCET analysis](https://silentzero.ooo/wiki/concepts/wcet-analysis.html.md): our reading is that the article shows the cost of making a large general-purpose kernel preemptible after the fact, path by path down to its logging. A small kernel built for timing from the start has far fewer such paths. Whether seL4 gets a sound bound is the open WCET question, and this article does not touch it.
- [Real time](https://silentzero.ooo/wiki/concepts/real-time.html.md): the article gives the Linux case of [misconceptions about real-time computing](https://silentzero.ooo/wiki/sources/1988-stankovic-misconceptions-real-time.html.md)'s point that time cannot be an afterthought. Our reading; the article does not cite Stankovic.

## For Silent Zero

Section 6 of the paper names an agent on hardened Linux plus a separate safety controller as the obvious alternative to Silent Zero, and says Linux supports real time with PREEMPT_RT. The article confirms that the alternative is real and was nearly complete in 2023, and it shows how much work real time took in Linux. It gives no latency bound, so it does not change the comparison. Since version 2026-12-25-v0.20 the paper cites the article in Section 4 for how long real time took in Linux. No `design/` page changes state.

## Related pages

- [Real-time loops](https://silentzero.ooo/wiki/design/real-time-loops.html.md)
- [Real time](https://silentzero.ooo/wiki/concepts/real-time.html.md)
- [WCET analysis](https://silentzero.ooo/wiki/concepts/wcet-analysis.html.md)
- [PREEMPT_RT](https://silentzero.ooo/wiki/systems/preempt-rt.html.md)
- [Linux kernel documentation: real-time preemption](https://silentzero.ooo/wiki/sources/nd-linux-real-time-preemption.html.md)
- [misconceptions about real-time computing](https://silentzero.ooo/wiki/sources/1988-stankovic-misconceptions-real-time.html.md)
- [the pull request that enabled PREEMPT_RT in mainline Linux](https://silentzero.ooo/wiki/sources/2024-gleixner-git-pull-sched.html.md)
