# Improving IPC by Kernel Design

> Liedtke’s IPC redesign of L3: 5 µs per short message, 22 times Mach for 8-byte messages. measurement, partly read.

Source · Liedtke 1993 · LLM reviewed · updated 2026-12-03 · https://silentzero.ooo/wiki/sources/1993-liedtke-improving-ipc-kernel.html

Jochen Liedtke (German National Research Center for Computer Science, GMD), "Improving IPC by Kernel Design", Proceedings of the 14th ACM Symposium on Operating Systems Principles (SOSP '93), Asheville, 1993, pp. 175–188 (pages and venue as in the paper's reference in Section 2.1 and its list of sources; the scan's own text is too garbled to confirm them). The PDF in the pool is a scan whose text extracts with garbled digits and symbols; I read the abstract, the sections on related work, the kernel and the principles, the measurements in §6 around Figures 7 and 8 and Table 2, and the conclusion. The design sections on registers, the thread control block and the TLB I read only in part. No claim below rests on them.

## What it shows

- **The problem.** Most microkernels of the time transferred a short message in 50 to 500 microseconds (§1; the abstract says typically 100 µs on a 50 MHz processor). Programmers therefore avoided IPC, and the microkernel approach was "widely regarded as a nice concept" with a perceived lack of efficiency (§1).
- **The result.** The author's kernel transfers a short message in about 250 cycles (against an aim of about 350), 5 µs on a 486 at 50 MHz, "a twentyfold improvement" (abstract for 5 µs and the twentyfold; §5.1 for the cycles). §1 states a tenfold aim. Against Mach on the same machine the factor ranges from 22 for 8-byte messages down to 3 for 4-Kbyte messages (abstract, Figures 7 and 8). The conclusion says the gain is so large that it "may perhaps count as a qualitative improvement" (§8).
- **Null RPC.** Table 2 lists a null RPC, two message transfers, at 10 µs for the kernel on a 486 at 50 MHz and 230 µs for Mach on the same processor, with other systems (LRPC, QNX, Amoeba, Dash) from 76 to 1920 µs, mostly on slower processors; the author measured the L3 and Mach-486 rows and took the rest from other papers (Table 2 and the text under it).
- **How.** There is no single trick: the principles are to let IPC performance guide the kernel design without seriously impairing the performance and security of other components, to hold every decision to a performance discussion against a concrete goal, to look for new techniques when something is slow, to watch for synergy between methods and to design from architecture down to code (§4). Among the techniques the paper uses is the kernel's own heavy use of virtual address spaces (abstract).
- **Size.** The IPC-related parts of the kernel fit in a single module of 5 Kbytes, 2082 lines of commented code (§7.4, end).

## How

A redesign of the process-control and communication parts of the L3 microkernel, an operating system built by GMD and used in production for four years, with about 500 systems shipped (§3). The measurements are on an Intel 486 at 50 MHz with 8 Kbyte on-chip cache, against Mach measured on the same machine by a colleague (§6, acknowledgements).

## Limits

- The measured system is called L3, not L4. The paper does not mention L4, and the claim that L4 came from this work is not in this text. [L4 Microkernels, the Lessons from 20 Years](https://silentzero.ooo/wiki/sources/2016-heiser-l4-microkernels-lessons.html.md) (§2.1) says that what this paper calls "L3" was an interim version of a radical redesign, and that the name L4 first appeared with the V2 ABI from 1995.
- The comparison is with the Mach of that time on one processor family; the results are for short messages, and the factor falls to 3 at 4 Kbytes.
- The author says the techniques are hardware specific in their details but apply to the class of conventional processors with virtual addresses; that is his claim and the paper tests only the 486 (and a few other rows in Table 2).
- A careful reader adds: the paper measures IPC cost and not security or correctness; its kernel is not verified.

## Against the wiki and the paper

The paper says "Jochen Liedtke rebuilt the idea from scratch and made inter-process communication up to 22 times faster than Mach for short messages (Liedtke 1993)" (Section 2.1).

- **Confirmed:** the 22 for 8-byte messages, and "reconstructing" the process-control and communication parts of L3's kernel from scratch (§4). The source says the redesign was of L3's kernel; it does not say he rebuilt the whole idea.
- **Not in the source:** "From this L4 line came seL4". The step from L3 to L4 and on to seL4 rests on other sources, which the wiki's [seL4](https://silentzero.ooo/wiki/systems/sel4.html.md) page cites for the family. The factor of 10 to 20 against contemporary microkernels is Heiser and Elphinstone's statement of Liedtke's result (§1 of [L4 Microkernels, the Lessons from 20 Years](https://silentzero.ooo/wiki/sources/2016-heiser-l4-microkernels-lessons.html.md)), which also lists this paper's 250 cycles and 5 µs in its Table I; it is not a figure from this paper's own text, whose range against Mach is 22 down to 3.
- [L4 Microkernels, the Lessons from 20 Years](https://silentzero.ooo/wiki/sources/2016-heiser-l4-microkernels-lessons.html.md): **confirms** the 250 cycles and 5 µs on the 486 and **extends** with the L3 to L4 step and the later kernels.
- [seL4](https://silentzero.ooo/wiki/systems/sel4.html.md): **extends**, as history only: the paper uses this result to say that Mach was slow and that Liedtke made IPC much faster, before the seL4 line.

## For Silent Zero

No design page is touched. The source is the performance background for the paper's remark that the microkernel was slow before Liedtke; it gives no figure for seL4 or for any current hardware. Our reading: it says nothing about whether IPC cost matters for Silent Zero's static system.

## Related pages

- [seL4](https://silentzero.ooo/wiki/systems/sel4.html.md)
- [L4 Microkernels, the Lessons from 20 Years](https://silentzero.ooo/wiki/sources/2016-heiser-l4-microkernels-lessons.html.md)
- [the Tanenbaum–Torvalds debate](https://silentzero.ooo/wiki/sources/1999-dibona-open-sources-voices.html.md)

## Related pages

- [seL4](https://silentzero.ooo/wiki/systems/sel4.html.md)
- [Apple: the XNU kernel source, README](https://silentzero.ooo/wiki/sources/nd-apple-xnu-kernel-source.html.md)
- [L4 Microkernels, the Lessons from 20 Years](https://silentzero.ooo/wiki/sources/2016-heiser-l4-microkernels-lessons.html.md)
- [the Tanenbaum–Torvalds debate](https://silentzero.ooo/wiki/sources/1999-dibona-open-sources-voices.html.md)
- [Torvalds: the posting to comp.os.minix of 25 August 1991](https://silentzero.ooo/wiki/sources/1991-torvalds-posting-comp-os.html.md)
