# Drivers

> User-mode drivers, the first verified Ethernet driver, DMA and the IOMMU as assumed, attacked in 2019 although enabled; device models from Verilog and Windows on x86-64 as first steps; the Pancake paper adds the language and its limits; Rattle models no device memory.

Design · LLM reviewed · updated 2026-12-20 · 17 sources · https://silentzero.ooo/wiki/design/drivers.html

In Silent Zero drivers run in user mode, each with access only to its own device. Legacy drivers, above all for graphics and AI accelerators, run in a Linux virtual machine on the agent's side. Where a device can write to memory directly and the IOMMU configuration is not proven, the driver joins the trusted base as *assumed* (paper, Section 3).

## What it must do

- Keep a faulty or hostile driver from reaching beyond its device and its queues.
- On the motion path, be correct, because a wrong command to a motor is a safety failure.
- Keep devices that write to memory directly within bounds.

## What exists, and what kind of evidence it is

| Claim | State | Evidence | Source |
| --- | --- | --- | --- |
| Drivers as user-level programs, except the kernel's timer | L3 already had user-mode drivers and all L4 kernels, seL4 included, keep them, with the timer and the interrupt-controller driver typically kept in the kernel | design | [seL4, Formal Verification of an OS Kernel](https://silentzero.ooo/wiki/sources/2009-klein-sel4-formal-verification.html.md), [L4 Microkernels, the Lessons from 20 Years](https://silentzero.ooo/wiki/sources/2016-heiser-l4-microkernels-lessons.html.md) (§3.3) |
| sDDF: single-threaded drivers, lock-free queues, the driver never touching the data | in use in LionsOS | design, benchmarks on slides | [The seL4 Device Driver Framework](https://silentzero.ooo/wiki/sources/2022-parker-sel4-device-driver.html.md), [Trustworthy Systems: LionsOS](https://silentzero.ooo/wiki/sources/2026-trustworthy-lionsos.html.md) |
| Performance comparable to or better than Linux | measured for networking and SD storage on Arm and x86, plotted figures, no worst case | measurement, by the system's authors | [Fast, Secure, Adaptable: LionsOS Design, Implementation and Performance](https://silentzero.ooo/wiki/sources/2025-heiser-fast-secure-adaptable.html.md), [The seL4 Device Driver Framework](https://silentzero.ooo/wiki/sources/2022-parker-sel4-device-driver.html.md), [MCS safety, an OS perspective](https://silentzero.ooo/wiki/sources/2026-heiser-mcs-safety-os.html.md) |
| A Pancake version of a LionsOS Ethernet driver, and the queue library, follow the device and OS protocols, move buffers correctly and meet a completion condition | proven, 2026 | SMT-based proof; trusted: the transpiler, the Viper backend and solver, a hand-written weak-memory encoding, a device model taken from the manual; the OS side is assumed to keep its queue contracts | [SMT-based Deductive Verification of Device Drivers](https://silentzero.ooo/wiki/sources/2026-tyler-smt-based-deductive.html.md); the language, compiler and an earlier Ethernet driver proof (2025): [Verifying Device Drivers with Pancake](https://silentzero.ooo/wiki/sources/2025-zhao-verifying-device-drivers.html.md) |
| Other LionsOS drivers verified | under way | none yet | [Trustworthy Systems: LionsOS](https://silentzero.ooo/wiki/sources/2026-trustworthy-lionsos.html.md) |
| Device models derived from a device's Verilog, as the specification a driver is verified against | first steps, September 2026: a HOL4 workflow and an annotation scheme, the specification format shown on OpenTitan's I²C controller; on the slides only address-decoding logic is marked verified; a December 2026 journal article by the same group presents an approach to obtain a provably correct device specification from open hardware, known here from its abstract, which says proofs of driver correctness would follow later | slides of a talk, no figures; an abstract | [Formalising device protocols for sDDF driver verification](https://silentzero.ooo/wiki/sources/2026-murphy-formalising-device-protocols.html.md), [provably correct device specifications from open hardware](https://silentzero.ooo/wiki/sources/2026-heiser-preventing-os-exploits.html.md) |
| Unmodified Linux drivers in a driver VM | available in LionsOS; drivers shown: GPU framebuffer, Ethernet, SD block, sound on one Arm board; a few weeks per device class | design and use | [Fast, Secure, Adaptable: LionsOS Design, Implementation and Performance](https://silentzero.ooo/wiki/sources/2025-heiser-fast-secure-adaptable.html.md), [MCS safety, an OS perspective](https://silentzero.ooo/wiki/sources/2026-heiser-mcs-safety-os.html.md) |
| The VM machinery on x86-64 | libvmm boots an unmodified Windows 11 and Linux guests, through UEFI firmware, with sDDF drivers; no isolation claim | a talk with a live demonstration | [Booting Windows on an x86-64 seL4-based VMM](https://silentzero.ooo/wiki/sources/2026-nguyen-booting-windows-x86-64.html.md) |
| Each driver sees only its own device | a configuration choice in Microkit; only interrupts are exclusive to one PD | design | [seL4 Microkit: User Manual, v2.3.0](https://silentzero.ooo/wiki/sources/nd-sel4-microkit-user-manual.html.md) |
| IOMMU/SMMU covered by the kernel proof | no verified configuration covers it | assumed | [seL4 Foundation: Verified Configurations](https://silentzero.ooo/wiki/sources/nd-sel4-verified-configurations.html.md) |
| An enabled IOMMU keeps a malicious device out of kernel memory | not so in general: attacks worked on macOS, FreeBSD and Linux with the IOMMU on; Windows mostly did not use it (2019, Intel and AMD hardware) | tests on nine machines | [Thunderclap](https://silentzero.ooo/wiki/sources/2019-markettos-thunderclap-exploring-vulnerabilities.html.md) |

## The paper and its sources

- Section 3's "each with access only to its own device registers (Parker 2022)": the slides support user-mode drivers with fewer privileges, not this wording. Our reading: [Microkit](https://silentzero.ooo/wiki/systems/microkit.html.md) lets the system description give each driver only its own registers, but does not enforce that, except for interrupts.
- Section 6 says devices that write to memory directly "have defeated IOMMU protection in Linux, macOS and FreeBSD" (Markettos et al. 2019). [Thunderclap](https://silentzero.ooo/wiki/sources/2019-markettos-thunderclap-exploring-vulnerabilities.html.md) confirms it, with two qualifications: on Linux and FreeBSD the authors had to switch the IOMMU on, and Windows was open too, because it mostly did not use the IOMMU. The tests ran on Intel and AMD machines in 2019; the Arm SMMU was not tested. See [IOMMU](https://silentzero.ooo/wiki/concepts/iommu.html.md).
- Section 5 and In brief on the verified Ethernet driver: confirmed by [SMT-based Deductive Verification of Device Drivers](https://silentzero.ooo/wiki/sources/2026-tyler-smt-based-deductive.html.md), with the trusted parts listed above. Whether LionsOS ships the verified Pancake driver is not stated; the earlier paper on the language, compiler and a first Ethernet driver says it "will be made available" as a choice beside the C driver, and states that its transpiler is unverified and that no single theorem links the driver proof to the compiler theorem ([Verifying Device Drivers with Pancake](https://silentzero.ooo/wiki/sources/2025-zhao-verifying-device-drivers.html.md)).
- The driver VM is cited to Heiser et al. 2025 ([Fast, Secure, Adaptable: LionsOS Design, Implementation and Performance](https://silentzero.ooo/wiki/sources/2025-heiser-fast-secure-adaptable.html.md)), which shows a framebuffer, Ethernet, SD and sound driver in VMs. The paper's "above all graphics and AI accelerators" goes beyond that list: no accelerator appears there.

- Section 6 says GPUs "have leaked memory between processes" with one flaw exposing about 181 MB per query (Trail of Bits 2024). [LeftoverLocals](https://silentzero.ooo/wiki/sources/2024-trail-leftoverlocals-listening-llm.html.md) confirms it for AMD, Apple and Qualcomm GPUs from the authors' tests, and for some Imagination GPUs on Google's confirmation, as of January 2024; the 181 MB was measured on an AMD Radeon RX 7900 XT with a 7B model in llama.cpp. Our reading: the leak occurs inside the GPU, which the source does not relate to IOMMUs, so a driver VM that passes a GPU through would inherit whatever isolation the GPU itself gives.
- A 2017 study of three verified distributed systems found most of its bugs in the shim between verified and unverified code, such as a `recv` call assumed to return a whole request ([an empirical study of bugs in formally verified distributed systems](https://silentzero.ooo/wiki/sources/2017-fonseca-empirical-study-correctness.html.md), through a blog summary). Our reading: a driver island and its IOMMU setup are such a seam in Silent Zero; the study concerns no drivers or kernels.

## Open

- A verified language does not help here yet. [Rattle](https://silentzero.ooo/wiki/systems/rattle.html.md) models no device memory, volatile accesses or interrupts in its intermediate code, and its x86 model has no device memory either ([Anthropic 2026e: Rattle (repository, research preview)](https://silentzero.ooo/wiki/sources/2026-anthropic-rattle.html.md), `rattle/logic/semantics/README.md`, `x86-model/x86/README.md`). Our reading: drivers written in it could not be proved today, on any architecture.
- No verified driver for a bus to motor controllers (serial, CAN, I²C) exists in the sources, though drivers on the motion path are where correctness matters most.
- The verified driver's device model is translated from the manual by hand; specifications from the device's Verilog are work in progress ([SMT-based Deductive Verification of Device Drivers](https://silentzero.ooo/wiki/sources/2026-tyler-smt-based-deductive.html.md), §3.3.1). The September 2026 talk describes the workflow on an open RISC-V system on chip and lists a decompiler from Verilog as future work ([Formalising device protocols for sDDF driver verification](https://silentzero.ooo/wiki/sources/2026-murphy-formalising-device-protocols.html.md)). Our reading: it needs the device's Verilog, which the slides do not discuss and which a board such as the pib's Raspberry Pi does not offer in the sources here.
- Microkit describes IO address spaces backed by an IOMMU or SMMU in general terms, and states the mapping explicitly only for x86 ([seL4 Microkit: User Manual, v2.3.0](https://silentzero.ooo/wiki/sources/nd-sel4-microkit-user-manual.html.md)); no verified kernel configuration covers the IOMMU. Whether the pib's Raspberry Pi has an IOMMU at all is not answered by a source in the wiki.
- Which Thunderclap attack classes reach a system whose drivers run in user mode with page-aligned buffers is not answered by any source in the wiki; our reading is in [Thunderclap](https://silentzero.ooo/wiki/sources/2019-markettos-thunderclap-exploring-vulnerabilities.html.md).

## Sources

- [an empirical study of bugs in formally verified distributed systems](https://silentzero.ooo/wiki/sources/2017-fonseca-empirical-study-correctness.html.md)
- [Anthropic 2026e: Rattle (repository, research preview)](https://silentzero.ooo/wiki/sources/2026-anthropic-rattle.html.md)
- [Booting Windows on an x86-64 seL4-based VMM](https://silentzero.ooo/wiki/sources/2026-nguyen-booting-windows-x86-64.html.md)
- [Fast, Secure, Adaptable: LionsOS Design, Implementation and Performance](https://silentzero.ooo/wiki/sources/2025-heiser-fast-secure-adaptable.html.md)
- [Formalising device protocols for sDDF driver verification](https://silentzero.ooo/wiki/sources/2026-murphy-formalising-device-protocols.html.md)
- [L4 Microkernels, the Lessons from 20 Years](https://silentzero.ooo/wiki/sources/2016-heiser-l4-microkernels-lessons.html.md)
- [LeftoverLocals](https://silentzero.ooo/wiki/sources/2024-trail-leftoverlocals-listening-llm.html.md)
- [MCS safety, an OS perspective](https://silentzero.ooo/wiki/sources/2026-heiser-mcs-safety-os.html.md)
- [provably correct device specifications from open hardware](https://silentzero.ooo/wiki/sources/2026-heiser-preventing-os-exploits.html.md)
- [seL4 Foundation: Verified Configurations](https://silentzero.ooo/wiki/sources/nd-sel4-verified-configurations.html.md)
- [seL4 Microkit: User Manual, v2.3.0](https://silentzero.ooo/wiki/sources/nd-sel4-microkit-user-manual.html.md)
- [seL4, Formal Verification of an OS Kernel](https://silentzero.ooo/wiki/sources/2009-klein-sel4-formal-verification.html.md)
- [SMT-based Deductive Verification of Device Drivers](https://silentzero.ooo/wiki/sources/2026-tyler-smt-based-deductive.html.md)
- [The seL4 Device Driver Framework](https://silentzero.ooo/wiki/sources/2022-parker-sel4-device-driver.html.md)
- [Thunderclap](https://silentzero.ooo/wiki/sources/2019-markettos-thunderclap-exploring-vulnerabilities.html.md)
- [Trustworthy Systems: LionsOS](https://silentzero.ooo/wiki/sources/2026-trustworthy-lionsos.html.md)
- [Verifying Device Drivers with Pancake](https://silentzero.ooo/wiki/sources/2025-zhao-verifying-device-drivers.html.md)

## Related pages

- [Many robots](https://silentzero.ooo/wiki/design/many-robots.html.md)
- [The static system](https://silentzero.ooo/wiki/design/static-system.html.md)
- [IOMMU](https://silentzero.ooo/wiki/concepts/iommu.html.md)
- [Proof automation](https://silentzero.ooo/wiki/concepts/proof-automation.html.md)
- [Time-Sensitive Networking (TSN)](https://silentzero.ooo/wiki/concepts/time-sensitive-networking.html.md)
- [Microkit](https://silentzero.ooo/wiki/systems/microkit.html.md)
- [Rattle](https://silentzero.ooo/wiki/systems/rattle.html.md)
- [AutoRocq](https://silentzero.ooo/wiki/sources/2025-tu-agentic-verification-software.html.md)
- [CapBuddy, physical memory management on a capability microkernel](https://silentzero.ooo/wiki/sources/2026-lu-capbuddy-efficient-physical.html.md)
- [IEEE 802.1: the Time-Sensitive Networking Task Group](https://silentzero.ooo/wiki/sources/nd-ieee-time-sensitive-networking.html.md)
- [MachCSL, the xv6 kernel proved on RISC-V with AI agents](https://silentzero.ooo/wiki/sources/2026-kaashoek-extending-concurrent-separation.html.md)
- [R2C2, checking C-to-Rust translations with proofs](https://silentzero.ooo/wiki/sources/2026-kim-translation-validation-llvm.html.md)
- [safeL4, a Rust microkernel without hardware isolation between its domains](https://silentzero.ooo/wiki/sources/2026-xu-safel4-rethinking-safe.html.md)
- [seL4 for reliability](https://silentzero.ooo/wiki/sources/2026-heiser-sel4-operating-systems.html.md)
- [Time-Sensitive Networking for robotics](https://silentzero.ooo/wiki/sources/2018-gutierrez-time-sensitive-networking.html.md)
- [Tinkerforge: Servo Bricklet 2.0 firmware](https://silentzero.ooo/wiki/sources/nd-tinkerforge-servo-bricklet-2.html.md)
- [Verus, a practical foundation for systems verification](https://silentzero.ooo/wiki/sources/2024-lattuada-verus-practical-foundation.html.md)
