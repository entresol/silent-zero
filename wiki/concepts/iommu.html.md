# IOMMU

> The memory management unit for devices: what it limits, and the 2019 attacks that worked although it was on.

Concept · LLM reviewed · updated 2026-12-03 · 4 sources · https://silentzero.ooo/wiki/concepts/iommu.html

A memory management unit for devices. Devices such as network cards, storage controllers and GPUs read and write memory directly (DMA). An IOMMU sits between them and main memory, translates the addresses a device uses and applies access rights, much as the processor's MMU does for processes. Intel calls it VT-d, AMD AMD-Vi, Arm the System MMU (SMMU) ([Thunderclap](https://silentzero.ooo/wiki/sources/2019-markettos-thunderclap-exploring-vulnerabilities.html.md), Section II-D).

## State, as published

- Switching it on is not enough. Thunderclap showed attacks that work although the IOMMU is on: mappings are page-sized, so a buffer drags in its neighbours; mappings stay open too long; and a device can claim a translation feature that skips the IOMMU ([Thunderclap](https://silentzero.ooo/wiki/sources/2019-markettos-thunderclap-exploring-vulnerabilities.html.md)).
- In 2019 the IOMMU was off by default on most systems the authors tested.
- Why microkernels care: the authors of an L4 retrospective call IOMMUs, which came with hardware support for virtualisation, "one really significant architectural advance", because before them user-level drivers for DMA devices had to be trusted or controlled by paravirtualisation ([L4 Microkernels, the Lessons from 20 Years](https://silentzero.ooo/wiki/sources/2016-heiser-l4-microkernels-lessons.html.md), §5.3). They say nothing about attacks that work with the IOMMU on.
- In seL4, no verified kernel configuration covers address translation for devices ([seL4 Foundation: Verified Configurations](https://silentzero.ooo/wiki/sources/nd-sel4-verified-configurations.html.md)). Microkit describes IO address spaces in general terms and states the mapping explicitly only for x86 ([seL4 Microkit: User Manual, v2.3.0](https://silentzero.ooo/wiki/sources/nd-sel4-microkit-user-manual.html.md)).

## Related

[Drivers](https://silentzero.ooo/wiki/design/drivers.html.md), [Root of trust and firmware](https://silentzero.ooo/wiki/design/root-of-trust.html.md), [seL4](https://silentzero.ooo/wiki/systems/sel4.html.md).

## Open questions

- Which of the Thunderclap attack classes apply to a system with user-mode drivers and page-aligned buffers, as in [LionsOS](https://silentzero.ooo/wiki/systems/lionsos.html.md); no source in the wiki says.
- Whether the Raspberry Pi 4 has an IOMMU at all (see [Drivers](https://silentzero.ooo/wiki/design/drivers.html.md)).

## Sources

- [L4 Microkernels, the Lessons from 20 Years](https://silentzero.ooo/wiki/sources/2016-heiser-l4-microkernels-lessons.html.md)
- [seL4 Foundation: Verified Configurations](https://silentzero.ooo/wiki/sources/nd-sel4-verified-configurations.html.md)
- [seL4 Microkit: User Manual, v2.3.0](https://silentzero.ooo/wiki/sources/nd-sel4-microkit-user-manual.html.md)
- [Thunderclap](https://silentzero.ooo/wiki/sources/2019-markettos-thunderclap-exploring-vulnerabilities.html.md)

## Related pages

- [Drivers](https://silentzero.ooo/wiki/design/drivers.html.md)
- [Root of trust and firmware](https://silentzero.ooo/wiki/design/root-of-trust.html.md)
- [The kernel](https://silentzero.ooo/wiki/design/kernel.html.md)
- [The static system](https://silentzero.ooo/wiki/design/static-system.html.md)
- [Memory-safe code](https://silentzero.ooo/wiki/concepts/memory-safe-code.html.md)
- [LionsOS](https://silentzero.ooo/wiki/systems/lionsos.html.md)
- [Microkit](https://silentzero.ooo/wiki/systems/microkit.html.md)
- [Raspberry Pi](https://silentzero.ooo/wiki/systems/raspberry-pi.html.md)
- [seL4](https://silentzero.ooo/wiki/systems/sel4.html.md)
- [Inside Halos for Robotics](https://silentzero.ooo/wiki/sources/2026-nvidia-inside-halos-robotics.html.md)
- [LeftoverLocals](https://silentzero.ooo/wiki/sources/2024-trail-leftoverlocals-listening-llm.html.md)
- [safeL4, a Rust microkernel without hardware isolation between its domains](https://silentzero.ooo/wiki/sources/2026-xu-safel4-rethinking-safe.html.md)
- [Verifying Device Drivers with Pancake](https://silentzero.ooo/wiki/sources/2025-zhao-verifying-device-drivers.html.md)
