# misconceptions about real-time computing

> Real time is not fast computing; time must be a first principle of the OS and “cannot be an afterthought”; end-to-end deadlines for teams of robots. position, full text.

Source · Stankovic 1988 · LLM reviewed · updated 2026-12-25 · https://silentzero.ooo/wiki/sources/1988-stankovic-misconceptions-real-time.html

John A. Stankovic, [Misconceptions about real-time computing: a serious problem for next-generation systems](https://doi.org/10.1109/2.7053), IEEE Computer 21(10), October 1988, pp. 10–19. We read it in full in the scanned IEEE copy on the author's university page. The text was taken from the scan by character recognition, so quoted phrases were checked against the page images. Page numbers below are the journal's.

## What it shows

The article is a position paper. It defines real-time computing, lists eight misconceptions and names the research a next generation of real-time systems would need. It reports no measurement and no proof.

- **The definition.** In real-time computing, the correctness of a system depends on the logical result of a computation and also on the time at which the result is produced (p. 10). Its examples run from the control of laboratory experiments and car engines to avionics and robotics.
- **A science of real time.** The first misconception is that real-time design has no science in it. The author grants that it is mostly ad hoc and sees a scientific basis emerging, in scheduling for example (p. 11).
- **Real time is not fast computing.** Fast computing aims at a low average response time over a set of tasks; real-time computing aims at meeting the timing requirement of each single task. The property that matters most is predictability, behaviour "as deterministic as necessary" to meet the specification. Speed helps but guarantees no predictability (p. 11).
- **Testing does not show timing.** The author asks how anyone would show that the fastest hardware and software actually meet a set of timing requirements, and answers that testing does not. The example is the first flight of the space shuttle, which a timing bug delayed. A transient overload during initialization, with a probability of 1 in 67, put the redundant processors out of step, although the software had been tested and simulated at length. Formal verification together with testing would be "significantly better", though not the whole answer (p. 11).
- **Faster hardware does not remove the problem.** More processors raise throughput but meet no deadline by themselves; task and communication scheduling may get harder with more hardware, and more computing power has historically invited more demanding applications (p. 11).
- **The other misconceptions.** Five more stand on p. 12. They hold that real-time programming means assembly code, interrupt priorities and device drivers; that real-time research is performance engineering; that operations research and other fields have solved its problems; that a guarantee is meaningless because hardware may fail and software has bugs; and that real-time systems run in a static environment. Against the argument about guarantees, the author says designers should guarantee what lies within their control. Against the last, the article notes that real-time hardware may stay in the field for 15 years or more.
- **Time in coordination.** The Byzantine generals problem is unsolvable for fully asynchronous systems and solvable when the generals vote in rounds, which is a timing constraint (p. 12).
- **Time as a first principle of the operating system.** A next-generation real-time operating system needs at least three changes (pp. 14–15). Time must become a central principle of the system and "cannot be an afterthought". The paradigm of tasks requesting resources like random processes must give way to one in which every primitive and every interaction between tasks is bounded and predictable. Resource allocation must be integrated across processor, memory, communication and input and output, because scheduling one resource at a time does not let a task meet its deadline.
- **End to end.** In a distributed system, timing constraints apply to chains of cooperating tasks, from sensor processing through communication to application logic, under one end-to-end deadline (p. 14, Figure 1). The author names teams of robots in hazardous environments among the applications that need such systems (p. 14).
- **Languages and runtimes.** Ada's delay statement sets only a lower bound on when a task runs again, and Ada tasking allows a high-priority task to wait for a low-priority one for an unpredictable time (pp. 11, 15). Garbage collection makes a maximum system latency difficult, if not impossible, to guarantee (p. 16). Schedulability might be checked at compile time, much as types are (p. 16).
- **Communication.** Real-time communication must meet each message's timing requirement, and network scheduling must combine with processor scheduling into scheduling for the whole system (pp. 17–18). The architecture section names interprocess communication among the issues of a distributed real-time architecture (p. 17).

The author also states expectations, which the article cannot show. In the author's view, next-generation systems will be distributed, adaptive and long-lived, will include AI components, and will cause "economic, human, and ecological catastrophes" if their timing constraints are not met (pp. 10, 11, 18).

## How

An essay for a general computing audience. It draws on a workshop at Carnegie Mellon University on fundamental issues in distributed real-time systems and names a longer technical report as its companion (p. 18, Acknowledgments; reference 1). Arguments rest on examples and on the cited literature, among them Liu and Layland's 1973 scheduling paper and the Spring kernel (references 7 and 9); neither is in the pool.

## Limits

The author calls the article high level and meant for readers outside real-time research (p. 13). Its examples (Ada tasking, the shuttle) and its picture of the field date from 1988.

A careful reader adds:

- The article uses "hard real-time" and "hard deadlines" (pp. 15, 16) but does not define hard and soft real time. A definition of that distinction needs another source.
- Summaries of the eight misconceptions should be checked against the article itself. It does not list predictability as a misconception; it calls predictability the goal (p. 11).
- The 1 in 67 figure is the author's report of the shuttle bug; the article gives no source for it.

## Against the wiki

- [Real time](https://silentzero.ooo/wiki/concepts/real-time.html.md): gives the classic definition and the distinction between fast and predictable that the concept page can rest on.
- [Real-time loops](https://silentzero.ooo/wiki/design/real-time-loops.html.md): extends it. Our reading: the page's requirement of a bounded response time "whatever the agent does" is Stankovic's predictability; the article's end-to-end chain from sensor processing through communication to application logic (p. 14, Figure 1) is the shape of the robot loop, and its warning about garbage collection (p. 16) bears on runtimes such as [TypeGo](https://silentzero.ooo/wiki/systems/typego.html.md), which runs in Python.
- [WCET analysis](https://silentzero.ooo/wiki/concepts/wcet-analysis.html.md): confirms the motivation. Testing does not show that timing holds; a bound has to be derived. The article names schedulability analysis and quantitative verification (deadlines, rates), not WCET by that name.
- [Mixed criticality](https://silentzero.ooo/wiki/concepts/mixed-criticality.html.md) and [The kernel](https://silentzero.ooo/wiki/design/kernel.html.md): our reading is that MCS budgets answer the article's call for bounded, predictable operating-system primitives in part; budgets bound processor time only, while the article asks for integrated allocation of all resources, which matches the paper's own caveat in Section 4 that a CPU budget is no end-to-end guarantee.
- [PREEMPT_RT](https://silentzero.ooo/wiki/systems/preempt-rt.html.md) and [Linux kernel documentation: real-time preemption](https://silentzero.ooo/wiki/sources/nd-linux-real-time-preemption.html.md): the article's point that time "cannot be an afterthought" is the general form of what [the real realtime preemption end game](https://silentzero.ooo/wiki/sources/2023-corbet-real-realtime-preemption.html.md) reports for Linux, where real time was added to a general-purpose kernel over two decades. Our reading; the article predates Linux.
- [Byzantine faults](https://silentzero.ooo/wiki/concepts/byzantine-faults.html.md), [Lamport, Shostak and Pease: The Byzantine Generals Problem (1982)](https://silentzero.ooo/wiki/sources/1982-lamport-byzantine-generals-problem.html.md): adds that the generals problem becomes solvable with rounds, a timing assumption (p. 12).
- [response times of ROS 2 processing chains](https://silentzero.ooo/wiki/sources/2019-casini-ros2-response-time.html.md): confirms from the other side. Casini et al. find priority inversion in the ROS 2 executor; our reading is that the article's Ada example, a high-priority task waiting for a low-priority one for an unpredictable time (p. 15), is the same class of problem.

## For Silent Zero

The paper defines real time in Section 1 as computing in which a result counts only if it arrives before its deadline, and says the kernel protects processor time "from the first line of code". Stankovic's definition makes the time of a result part of its correctness. Our reading: it is broader than the paper's and consistent with it, the article's "cannot be an afterthought" supports the paper's ordering, Since version 2026-12-25-v0.20 the paper cites the article at the opening of Section 4, for the difference between real time and speed and for time as a principle that cannot be added later.

The article's call for end-to-end bounds across processor, communication and input and output bears on [Real-time loops](https://silentzero.ooo/wiki/design/real-time-loops.html.md) and [The safety path](https://silentzero.ooo/wiki/design/safety-path.html.md); it adds requirements and changes no state. No `design/` page changes state.

## Related pages

- [Many robots](https://silentzero.ooo/wiki/design/many-robots.html.md)
- [Real-time loops](https://silentzero.ooo/wiki/design/real-time-loops.html.md)
- [The kernel](https://silentzero.ooo/wiki/design/kernel.html.md)
- [The safety path](https://silentzero.ooo/wiki/design/safety-path.html.md)
- [Byzantine faults](https://silentzero.ooo/wiki/concepts/byzantine-faults.html.md)
- [Mixed criticality](https://silentzero.ooo/wiki/concepts/mixed-criticality.html.md)
- [Real time](https://silentzero.ooo/wiki/concepts/real-time.html.md)
- [WCET analysis](https://silentzero.ooo/wiki/concepts/wcet-analysis.html.md)
- [PREEMPT_RT](https://silentzero.ooo/wiki/systems/preempt-rt.html.md)
- [TypeGo](https://silentzero.ooo/wiki/systems/typego.html.md)
- [Lamport, Shostak and Pease: The Byzantine Generals Problem (1982)](https://silentzero.ooo/wiki/sources/1982-lamport-byzantine-generals-problem.html.md)
- [Linux kernel documentation: real-time preemption](https://silentzero.ooo/wiki/sources/nd-linux-real-time-preemption.html.md)
- [response times of ROS 2 processing chains](https://silentzero.ooo/wiki/sources/2019-casini-ros2-response-time.html.md)
- [the pull request that enabled PREEMPT_RT in mainline Linux](https://silentzero.ooo/wiki/sources/2024-gleixner-git-pull-sched.html.md)
- [the real realtime preemption end game](https://silentzero.ooo/wiki/sources/2023-corbet-real-realtime-preemption.html.md)
