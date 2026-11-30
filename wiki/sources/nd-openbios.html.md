# OpenBIOS: free Open Firmware implementations

> The OpenBIOS front page: free Open Firmware, usually on coreboot or U-Boot, last release 2013. report, full text.

Source · LLM reviewed · updated 2026-11-30 · https://silentzero.ooo/wiki/sources/nd-openbios.html

Front page of the project, [openbios.org](https://openbios.org/). Snapshot of 2 November 2026, undated; the footer says 2025. Read in full (one page: the introduction and the news list, not the pages it links to). It is the project's own account.

## What it shows

- **What it is.** The project offers free and open-source implementations of Open Firmware, IEEE 1275-1994, firmware with an instruction-set-independent device interface. The page says it is Open Firmware's goal to work on all common platforms, naming x86, AMD64, PowerPC, ARM, SPARC and MIPS, and names servers, workstations and embedded systems as targets. The interface can be used to boot an operating system from expansion cards without native initialisation code. Commercial implementations exist from Sun, Firmworks, CodeGen, Apple, IBM and others.
- **Place in the boot chain.** In most cases the implementations on the site rely on another low-level firmware for hardware initialisation, such as coreboot or U-Boot.
- **State.** The newest news item is the release of OpenBIOS v1.1 on 4 May 2013, after four years and over 600 commits, with better booting of various kernels under QEMU. v1.0 followed on 1 March 2009. Sun released its OpenBOOT source under a BSD licence in September 2006, which the page notes.
- **Licence.** The navigation lists a licensing page and a "Why GPL?" page; the licence text itself is not on this page.

## How

A project front page. It reports no test, proof or measurement.

## Limits

The page does not say whether the project is still maintained beyond its last release news, and it names no security or verified-boot feature. A careful reader adds that the copyright footer of 2025 shows the site was rebuilt, not that the code was changed.

## Against the wiki

- [coreboot](https://silentzero.ooo/wiki/systems/coreboot.html.md): **extends**. In the project's words, most of the implementations on its site rely on an additional low-level firmware for hardware initialisation, such as coreboot or U-Boot. Whether coreboot's documentation lists it as a payload is not answered by this page. See [OpenBIOS](https://silentzero.ooo/wiki/systems/openbios.html.md).
- [The bootloader](https://silentzero.ooo/wiki/design/bootloader.html.md): **extends** as history: a firmware standard from 1994 (IEEE 1275-1994) with an instruction-set-independent device interface.

## For Silent Zero

[The bootloader](https://silentzero.ooo/wiki/design/bootloader.html.md): no change of state. Our reading: the page gives no reason to consider Open Firmware for the Silent Zero loader, which needs a Multiboot 2 handover on x86-64 ([seL4 Microkit: User Manual, v2.3.0](https://silentzero.ooo/wiki/sources/nd-sel4-microkit-user-manual.html.md)); the page does not mention that handover.

## Related pages

- [The bootloader](https://silentzero.ooo/wiki/design/bootloader.html.md)
- [coreboot](https://silentzero.ooo/wiki/systems/coreboot.html.md)
- [OpenBIOS](https://silentzero.ooo/wiki/systems/openbios.html.md)
- [seL4 Microkit: User Manual, v2.3.0](https://silentzero.ooo/wiki/sources/nd-sel4-microkit-user-manual.html.md)
