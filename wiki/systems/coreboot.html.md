# coreboot

> Open firmware in stages with a fixed payload; verified and measured boot; closed vendor parts on x86, its payloads, Heads, LinuxBoot and oreboot; Open Firmware and the TCG’s PC profile.

System · LLM reviewed · updated 2026-11-30 · 13 sources · https://silentzero.ooo/wiki/systems/coreboot.html

Open-source firmware that initialises a machine and hands over to a payload. It is built from stages, each loading the next: bootblock, an optional verstage for [verified boot](https://silentzero.ooo/wiki/concepts/verified-boot.html.md), romstage (DRAM), postcar, ramstage (devices, tables, lockdown) and the payload, which is fixed in coreboot's file system and cannot be chosen at run time ([coreboot: architecture and boot stages](https://silentzero.ooo/wiki/sources/nd-coreboot-architecture.html.md)).

## State, October 2026

Documentation for version 26.09. Verified boot (vboot) roots trust in the write-protected part of the SPI flash and verifies read-write firmware against a root key there, with A/B update slots and a recovery path; it requires a TPM ([coreboot: verified boot (vboot)](https://silentzero.ooo/wiki/sources/nd-coreboot-vboot.html.md)). Measured boot records hashes of what runs into TPM registers and works without vboot ([coreboot: measured boot](https://silentzero.ooo/wiki/sources/nd-coreboot-measured-boot.html.md)).

## What remains closed

The read-write firmware includes processor-specific binaries such as `fspm.bin` and `fsps.bin`, in our reading Intel's memory and silicon initialisation ([coreboot: verified boot (vboot)](https://silentzero.ooo/wiki/sources/nd-coreboot-vboot.html.md)). The first measurement is taken by coreboot's own boot block; Intel Boot Guard and AMD Hardware Validated Boot root only the verification of that block in hardware ([coreboot: measured boot](https://silentzero.ooo/wiki/sources/nd-coreboot-measured-boot.html.md)).

On AMD machines the image also carries firmware for the Platform Security Processor, an on-die processor that, according to coreboot's guide, initialises the silicon before the x86 cores start; coreboot's tools assemble the firmware images into its image ([coreboot: AMD PSP firmware integration guide](https://silentzero.ooo/wiki/sources/nd-coreboot-amd-psp.html.md), [AMD Platform Security Processor (PSP)](https://silentzero.ooo/wiki/systems/amd-psp.html.md)). On Intel boards coreboot calls Intel's FSP and collects its bugs itself, since Intel does not list them ([coreboot: Intel FSP documentation](https://silentzero.ooo/wiki/sources/nd-coreboot-intel-fsp.html.md), [Intel Firmware Support Package (FSP)](https://silentzero.ooo/wiki/systems/intel-fsp.html.md)). Free firmware on Intel boards also depends on the ME, a signed co-processor whose firmware the me_cleaner project can only reduce ([me_cleaner (repository README)](https://silentzero.ooo/wiki/sources/nd-me-cleaner.html.md), [Intel Management Engine (ME)](https://silentzero.ooo/wiki/systems/intel-me.html.md)).

## Payloads

The payload can be any statically linked ELF binary, SeaBIOS, edk2, GRUB2, Linux or Heads ([coreboot: payloads](https://silentzero.ooo/wiki/sources/nd-coreboot-payloads.html.md)). The documentation page does not say whether any of them can start a Multiboot 2 image, which Microkit needs ([seL4 Microkit: User Manual, v2.3.0](https://silentzero.ooo/wiki/sources/nd-sel4-microkit-user-manual.html.md)).

[Dasharo: supported hardware](https://silentzero.ooo/wiki/sources/nd-dasharo-overview.html.md) lists the boards on which the Dasharo distribution of coreboot is supported, in three support tiers, with a table that compares the size of its closed part with the vendor image (smaller on all but one of its 23 rows, none at -100%); one laptop package moves from coreboot with UEFI to coreboot with Heads.

[Heads](https://silentzero.ooo/wiki/systems/heads.html.md) puts a Linux payload with TPM measurement and user-signed boot files into the ROM ([Heads: the project wiki's overview](https://silentzero.ooo/wiki/sources/nd-heads.html.md)). [LinuxBoot](https://silentzero.ooo/wiki/systems/linuxboot.html.md) is the wider idea of Linux as the bootloader; [oreboot](https://silentzero.ooo/wiki/systems/oreboot.html.md) is a Rust fork that currently plans to support only LinuxBoot payloads ([LinuxBoot: the project page](https://silentzero.ooo/wiki/sources/nd-linuxboot.html.md), [oreboot: the README](https://silentzero.ooo/wiki/sources/nd-oreboot.html.md)).

Two further references. [OpenBIOS](https://silentzero.ooo/wiki/systems/openbios.html.md) is a free Open Firmware implementation that, in its own words, usually relies on coreboot or U-Boot for hardware initialisation; its last release named on its page is from 2013 ([OpenBIOS: free Open Firmware implementations](https://silentzero.ooo/wiki/sources/nd-openbios.html.md)). The TCG's PC Client profile sets the PCR layout that PC firmware measures into; coreboot's documentation lists a different default, with its stages in PCR 2 ([TCG PC Client Platform Firmware Profile, version 1.06 revision 52](https://silentzero.ooo/wiki/sources/2023-tcg-pc-client-firmware-profile.html.md), [coreboot: measured boot](https://silentzero.ooo/wiki/sources/nd-coreboot-measured-boot.html.md); see [Measured boot](https://silentzero.ooo/wiki/concepts/measured-boot.html.md)).

## Licence and code

The documentation is licensed CC-by 4.0 ([coreboot: payloads](https://silentzero.ooo/wiki/sources/nd-coreboot-payloads.html.md)). The licence of the code is not yet covered by the wiki's sources.

## Open questions

- Which boards could run a Silent Zero loader as a coreboot payload, and what of their firmware stays closed. See [The bootloader](https://silentzero.ooo/wiki/design/bootloader.html.md).

## Sources

- [coreboot: AMD PSP firmware integration guide](https://silentzero.ooo/wiki/sources/nd-coreboot-amd-psp.html.md)
- [coreboot: architecture and boot stages](https://silentzero.ooo/wiki/sources/nd-coreboot-architecture.html.md)
- [coreboot: Intel FSP documentation](https://silentzero.ooo/wiki/sources/nd-coreboot-intel-fsp.html.md)
- [coreboot: measured boot](https://silentzero.ooo/wiki/sources/nd-coreboot-measured-boot.html.md)
- [coreboot: payloads](https://silentzero.ooo/wiki/sources/nd-coreboot-payloads.html.md)
- [coreboot: verified boot (vboot)](https://silentzero.ooo/wiki/sources/nd-coreboot-vboot.html.md)
- [Dasharo: supported hardware](https://silentzero.ooo/wiki/sources/nd-dasharo-overview.html.md)
- [Heads: the project wiki's overview](https://silentzero.ooo/wiki/sources/nd-heads.html.md)
- [LinuxBoot: the project page](https://silentzero.ooo/wiki/sources/nd-linuxboot.html.md)
- [me_cleaner (repository README)](https://silentzero.ooo/wiki/sources/nd-me-cleaner.html.md)
- [OpenBIOS: free Open Firmware implementations](https://silentzero.ooo/wiki/sources/nd-openbios.html.md)
- [oreboot: the README](https://silentzero.ooo/wiki/sources/nd-oreboot.html.md)
- [TCG PC Client Platform Firmware Profile, version 1.06 revision 52](https://silentzero.ooo/wiki/sources/2023-tcg-pc-client-firmware-profile.html.md)

## Related pages

- [The bootloader](https://silentzero.ooo/wiki/design/bootloader.html.md)
- [Measured boot](https://silentzero.ooo/wiki/concepts/measured-boot.html.md)
- [Verified boot](https://silentzero.ooo/wiki/concepts/verified-boot.html.md)
- [AMD openSIL](https://silentzero.ooo/wiki/systems/amd-opensil.html.md)
- [AMD Platform Security Processor (PSP)](https://silentzero.ooo/wiki/systems/amd-psp.html.md)
- [Heads](https://silentzero.ooo/wiki/systems/heads.html.md)
- [Intel Firmware Support Package (FSP)](https://silentzero.ooo/wiki/systems/intel-fsp.html.md)
- [Intel Management Engine (ME)](https://silentzero.ooo/wiki/systems/intel-me.html.md)
- [LinuxBoot](https://silentzero.ooo/wiki/systems/linuxboot.html.md)
- [OpenBIOS](https://silentzero.ooo/wiki/systems/openbios.html.md)
- [oreboot](https://silentzero.ooo/wiki/systems/oreboot.html.md)
- [AMD openSIL (repository README)](https://silentzero.ooo/wiki/sources/nd-amd-opensil.html.md)
- [Intel FSP binaries (repository README)](https://silentzero.ooo/wiki/sources/nd-intel-fsp-binaries.html.md)
- [seL4 Microkit: User Manual, v2.3.0](https://silentzero.ooo/wiki/sources/nd-sel4-microkit-user-manual.html.md)
