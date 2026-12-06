---
type: system
status: reviewed
sources: [2026-liu-corefi-core-calculus, nd-sel4-microkit-user-manual, 2026-trustworthy-lionsos, 2018-klein-formally-verified-software, 2026-microkit-release-2-4-0, 2026-heiser-trustworthy-systems-update, 2026-sison-two-interfaces-sel4, 2026-sel4-sel4-16-0, 2026-alhindi-taming-ai-agents]
glossary: Microkit
updated: 2026-12-06
---

# Microkit

A small operating system on [[sel4]] for systems whose structure is fixed at build time. One XML description declares the protection domains, memory regions, channels and interrupts, and the Microkit tool turns it into a single bootable image on Arm and RISC-V ([[nd-sel4-microkit-user-manual]]). [[lionsos]] is built with it ([[2026-trustworthy-lionsos]]).

## State, November 2026

Version 2.3.0 came with seL4 16.0.0 on 22 July 2026 with new features and breaking changes for x86_64 systems, according to the seL4 announcement ([[2026-sel4-sel4-16-0]]). Version 2.4.0, dated 30 October (2026 per [[2026-sel4-sel4-16-0]]), on seL4 17.0.0. It closed two authority leaks: a server could send capabilities over a reply, and a child domain received its parent's fault endpoint, so that in 2.3.1 it could send its parent fake faults and in 2.3.0 and earlier it could receive and consume the parent's faults ([[2026-microkit-release-2-4-0]]). The manual read for this page describes version 2.3.0 ([[nd-sel4-microkit-user-manual]]). Slides of the seL4 Summit, September 2026, add that protection domains can be started, stopped and upgraded at run time, and that x86-64 UEFI is "fully supported" ([[2026-heiser-trustworthy-systems-update]]). It always uses seL4's MCS configuration; multicore configurations exist beside the single-core default; boards include the Raspberry Pi 4B and CVA6 on a Genesys2 FPGA board ([[nd-sel4-microkit-user-manual]]). The manual calls Microkit "in principle, amenable to formal analysis" of safety and security, leaves such analysis "beyond the initial scope", and claims no verification of its tool, loader or initialiser; the tool can export each protection domain's capabilities in the Viper language for verification ([[nd-sel4-microkit-user-manual]]).

## The model in brief

- Protection domains are single-threaded event handlers with entry points for initialisation, notifications, protected procedure calls and faults of children; at most 63 per system.
- Channels connect exactly two protection domains. Memory regions can be shared, and the description can hand one domain capabilities to another's thread or address space; every path is declared in the description.
- Protected procedures go only to strictly higher priority, along an acyclic call graph, and must finish in bounded time, which is not enforced.
- Each domain has priority, budget and period, or runs passive on the scheduling context of whoever calls or notifies it. See [[mixed-criticality]].
- There are no timers or sleep calls; activity starts from interrupts.
- On Arm and RISC-V the tool checks at build time that the generated specification can be set up on the board.

All from [[nd-sel4-microkit-user-manual]].

A third-party preprint builds teams of agents on Microkit 2.3.1 and LionsOS under QEMU, one protection domain per agent and tool, with a generator that turns a policy file into the system description and a read of the capDL report before boot; it notes that verifying Microkit's setup code is under way ([[2026-alhindi-taming-ai-agents]], §2.2, §3.1, §5).

A formal model of Microkit systems by third parties treats protection domains, channels and memory regions as components of a process calculus with bounded buffers that drop when full. For systems with acyclic dependencies and partitioned guarded choices it proves deadlock freedom (in an open-system form) and determinism, resting on Microkit's own guarantees, and leaves the compiler and the link to running code open; it is a preprint ([[2026-liu-corefi-core-calculus]], §4.2, §5, §8).

## Licence and code

Not yet covered by the wiki's sources.

## Open questions

- How [[iommu|IOMMU]]-backed IO address spaces work on Arm and RISC-V; the manual describes them in general terms and states the mapping explicitly only for x86.
- The verification of Microkit's main handler loop by Paturel et al. assumes Hoare triples about seL4 system calls that have not been proved; proving them, including blocking Recv, is ongoing at UNSW ([[2026-sison-two-interfaces-sel4]], §2).
- What it would take to prove that a system description and its generated capDL specification enforce the intended authority, as CAmkES did for its descriptions ([[2018-klein-formally-verified-software]], §5.2).
