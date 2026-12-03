---
type: concept
status: reviewed
sources: [2019-markettos-thunderclap-exploring-vulnerabilities, nd-sel4-verified-configurations, nd-sel4-microkit-user-manual, 2016-heiser-l4-microkernels-lessons]
short: Memory protection against DMA devices
updated: 2026-12-03
---

# IOMMU

A memory management unit for devices. Devices such as network cards, storage controllers and GPUs read and write memory directly (DMA). An IOMMU sits between them and main memory, translates the addresses a device uses and applies access rights, much as the processor's MMU does for processes. Intel calls it VT-d, AMD AMD-Vi, Arm the System MMU (SMMU) ([[2019-markettos-thunderclap-exploring-vulnerabilities]], Section II-D).

## State, as published

- Switching it on is not enough. Thunderclap showed attacks that work although the IOMMU is on: mappings are page-sized, so a buffer drags in its neighbours; mappings stay open too long; and a device can claim a translation feature that skips the IOMMU ([[2019-markettos-thunderclap-exploring-vulnerabilities]]).
- In 2019 the IOMMU was off by default on most systems the authors tested.
- Why microkernels care: the authors of an L4 retrospective call IOMMUs, which came with hardware support for virtualisation, "one really significant architectural advance", because before them user-level drivers for DMA devices had to be trusted or controlled by paravirtualisation ([[2016-heiser-l4-microkernels-lessons]], §5.3). They say nothing about attacks that work with the IOMMU on.
- In seL4, no verified kernel configuration covers address translation for devices ([[nd-sel4-verified-configurations]]). Microkit describes IO address spaces in general terms and states the mapping explicitly only for x86 ([[nd-sel4-microkit-user-manual]]).

## Related

[[drivers]], [[root-of-trust]], [[sel4]].

## Open questions

- Which of the Thunderclap attack classes apply to a system with user-mode drivers and page-aligned buffers, as in [[lionsos]]; no source in the wiki says.
- Whether the Raspberry Pi 4 has an IOMMU at all (see [[drivers]]).
