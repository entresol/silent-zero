---
type: concept
status: reviewed
sources: [1988-stankovic-misconceptions-real-time, 2023-corbet-real-realtime-preemption, 2024-gleixner-git-pull-sched, nd-linux-real-time-preemption, 2026-heiser-mcs-safety-os, 2018-gutierrez-time-sensitive-networking]
glossary: Real time
updated: 2026-12-25
---

# Real time

A system is real-time when a result is correct only if it is logically right and also arrives in time. Stankovic put it that way in 1988, in an article written for readers outside the field ([[1988-stankovic-misconceptions-real-time]], pp. 10, 13). Our reading: the deadline is part of the specification, and a late answer can be as wrong as a false one.

This page is for readers who have not had to think about real time. The design pages assume it: [[real-time-loops]], [[mixed-criticality]], [[wcet-analysis]].

## What real time is not

Stankovic's article lists misconceptions that were common in 1988. Three of them still come up.

- **Real time is not speed.** Fast computing minimises the average response time; a real-time system must meet the timing requirement of each task. The goal is predictability. Faster hardware does not by itself show that a deadline is met ([[1988-stankovic-misconceptions-real-time]], p. 11). Our reading: a loop that answers in 1 ms on average and in 80 ms once an hour is fast and is not real-time at a 50 ms deadline.
- **Testing does not show timing.** A timing fault delayed the first flight of the space shuttle, and extensive testing and simulation had missed it. A transient overload at start-up, with a probability the author gives as 1 in 67, put the redundant processors out of step (p. 11).
- **A guarantee is not meaningless because hardware can fail.** Designers should guarantee what lies within their control (p. 12).

## Why it cannot be added later

Timing is a property of the whole path, not of one part. Stankovic asks three things of an operating system for real time. Time must be a central principle that "cannot be an afterthought". Every primitive and every interaction between tasks must be bounded and predictable. The system must plan allocation across processor, memory, communication and input and output together, because scheduling one resource at a time does not let a task meet its deadline ([[1988-stankovic-misconceptions-real-time]], pp. 14–15). In a distributed system the deadline applies end to end, to a chain from sensor through communication to the application, and the article names teams of robots among the applications (p. 14).

Our reading: Linux shows the cost of the other order. Real-time preemption first appeared in LWN in 2004. Its developers rewrote much of the core kernel, and in 2023 the last big obstacle was the kernel's message logging, `printk()`, which took about 300 patches from 2018 on ([[2023-corbet-real-realtime-preemption]]). On 20 September 2024 the pull request for Linux 6.12 said that "after twenty years of development" PREEMPT_RT could be enabled in the mainline kernel, on ARM64, RISC-V and x86 ([[2024-gleixner-git-pull-sched]]). Its aim, in the words of the 2023 report, is a "minimum (and predictable) delay" for the highest-priority process ([[2023-corbet-real-realtime-preemption]]). The kernel documentation names no bound and warns that shared caches, memory and buses can disturb it ([[nd-linux-real-time-preemption]]; [[preempt-rt]]).

## Hard and soft

The sources in this wiki do not yet define the two terms. Stankovic uses "hard real-time" and "hard deadlines" without defining them ([[1988-stankovic-misconceptions-real-time]], pp. 15–16). The page will give the distinction once a source for it is in the pool.

## In zOS

The paper defines real time as computing in which a result counts only if it arrives before its deadline, and says the kernel protects processor time "from the first line of code" (Section 1). Our reading: Stankovic's article supports both the definition and the order. Since version 2026-12-25-v0.20 the paper cites it at the opening of Section 4 for the difference between real time and speed, together with Linux's twenty years to PREEMPT_RT ([[2023-corbet-real-realtime-preemption]], [[2024-gleixner-git-pull-sched]]). In seL4 MCS, processor time is a capability with a budget the kernel enforces ([[2026-heiser-mcs-safety-os]]; [[mixed-criticality]]). A budget is no end-to-end bound on its own (Section 4), and a sound bound on the current kernel's worst-case execution time is still missing ([[wcet-analysis]], [[kernel]]). Between machines, the network joins the path, and its bound joins the end-to-end deadline ([[time-sensitive-networking]], [[many-robots]]).

## Open questions

- A plain, citable definition of hard, soft and firm real time for the glossary. The textbooks that give one were not reachable for this page.
