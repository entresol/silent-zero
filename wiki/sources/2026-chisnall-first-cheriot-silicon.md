---
type: source
id: 2026-chisnall-first-cheriot-silicon
status: reviewed
read: full
kind: report
sources: [2026-chisnall-first-cheriot-silicon]
updated: 2026-12-25
---

# Chisnall 2026: First CHERIoT silicon

David Chisnall, "First CHERIoT Silicon!", a post on the CHERIoT Platform site, 4 March 2026. [Post](https://cheriot.org/silicon/2026/03/04/cheriot-first-silicon.html). Read in full. In the post the author declares a conflict of interest as a co-founder of SCI Semiconductor, the company whose chip it announces.

## What it shows

- **The first chip.** SCI Semiconductor has the first silicon implementation of CHERIoT. A development board carries one of the first batch of ICENI chips back from the fab.
- **What the chip contains, by the post.** A complete CHERIoT system with the core CHERI properties (spatial memory safety, no pointer injection) and the CHERIoT extensions for deterministic use-after-free protection and auditable control over interrupt state. It uses the CHERIoT Ibex core at up to 250 MHz and adds features that, in the post's words, accelerate temporal safety and improve interrupt determinism; the post does not say which.
- **Before this.** CHERIoT had run only in software and on FPGAs: the executable model from the formal ISA specification, Google's MPact simulator, Microsoft's CHERIoT SAFE target on the Arty A7, and lowRISC's Sonata board.
- **Porting.** Code that works on CHERIoT SAFE or Sonata should be "very easy to port" to ICENI for production use, and code for the software simulators "should just work".

## How

A short announcement with a photograph. No figures beyond the clock rate, no data sheet, no price, no volume, no independent test.

## Limits

The author's conflict of interest is declared in the post.

A careful reader adds:

- **The vendor's own word.** Every property of the chip comes from a co-founder of its maker. Nothing in the post lets a reader check it.
- **"Production use" without production figures.** The post speaks of porting for production use and says nothing on availability. The earlier ISA 1.0 post by the same project planned mass production for 2026 ([[2025-cheriot-cheriot-isa-1]]); this post neither confirms nor changes that plan.
- **"Deterministic" means two things here.** Use-after-free protection is deterministic in the sense that it always catches the error; "interrupt determinism" refers to timing. The post gives no latency figure for either.
- **No proof.** The post mentions a formal ISA specification and an executable model built from it. It does not claim that the chip or the core was proved against it.

## Against the wiki

- [[cheriot]]: **extends**. The page's open question asked whether CHERIoT silicon exists beyond one company's plan for 2026. This post, dated March 2026, reports that the first chips are on a development board. It is still that one company, and its own word.
- [[2025-cheriot-cheriot-isa-1]]: **confirms** the chips' return from the fab that the November 2025 post expected.
- [[opentitan]]: **touches**. CHERIoT Ibex derives from the Ibex core of the OpenTitan project ([[2023-amar-cheriot-complete-memory]]), so the core of ICENI has its roots in that project. The post itself does not mention OpenTitan.
- [[risc-v]]: **extends** the page's distinction between the open ISA and the chips built on it with a microcontroller-class chip whose added features are named only in outline.

## For zOS

- [[root-of-trust]]: no change of state; the hardware layer stays *assumed*. Our reading: a microcontroller whose memory protection and compartments are checked by the processor is one answer to "why not put the security into a chip". CHERIoT is a 32-bit embedded architecture with its own RTOS ([[cheriot]]), not a platform for seL4 and the 64-bit boards zOS targets, and the post claims no proof of it.
- [[many-robots]]: our reading is that small capability-checked controllers like this one could sit at the edge of a robot, in actuators or sensors, under a zOS machine; the post discusses no such use.
