# HENSOLDT Cyber: MiG-V, "Made in Germany RISC-V"

> MiG-V, a RISC-V chip with one Ariane core and seL4 in ROM, from an archived vendor page of 2022. report, full text.

Source · LLM reviewed · updated 2026-12-25 · https://silentzero.ooo/wiki/sources/nd-hensoldt-mig-v-made.html

The product page of the MiG-V processor on the site of HENSOLDT Cyber GmbH, undated. [Page](https://hensoldt-cyber.com/mig-v/), read in full from the Internet Archive's copy of 8 January 2022. On 25 December 2026 the address redirected to the site of the parent group, hensoldt.net, and returned "not found"; the company no longer publishes the page at that address.

## What it shows

- **What the chip is for.** A general-purpose, logic-encrypted processor "Made in Germany" for high-security applications. The page says logic encryption hinders the insertion of hardware Trojans and gives the company full control of the design and production chain.
- **The core.** The page names Ariane, a 64-bit, six-stage, in-order, single-issue core implementing the RISC-V ISA; the chip has a single RV64IMAC core at 240 MHz, optionally 160 MHz.
- **The rest of the chip.** The page lists 1 MB of internal SRAM, 2 MB of internal flash, an SDRAM controller, two 10/100 Mbit/s Ethernet MACs, SPI, UART, I²C and JTAG; a PGA281 package, 3.3 V, and an operating range of −40 to +125 °C.
- **The software.** The chip "can be used together with" the formally verified seL4 microkernel, which the page says is hosted in the chip's internal ROM. The site's menu lists the company's operating system TRENTOS, its SDK and an evaluation board beside the chip.

## How

A vendor's product page with a description, a feature list and a contact form. It reports no measurement or evaluation and gives neither a price nor a date of availability.

## Limits

A careful reader adds:

- **The vendor's own word.** That logic encryption keeps Trojans out is the company's claim; the page cites no evaluation of it.
- **An undated page, read from an archive.** The copy is of January 2022. The company's press release of May 2021 already calls TRENTOS, built on seL4, the secure operating system for the MiG-V ([binary verification of seL4 on RISC-V](https://silentzero.ooo/wiki/sources/2021-hensoldt-extended-trustworthiness-binary.html.md)).
- **"Verified seL4 in ROM" is not a verified system.** seL4's proofs hold for particular configurations and platforms ([seL4 Foundation: Verified Configurations](https://silentzero.ooo/wiki/sources/nd-sel4-verified-configurations.html.md)); whether the build in the chip's ROM is one of them the page does not say.
- **No current state.** No source here says whether the chip is still made or sold. That the product page is gone in December 2026 is our observation, not a statement by the company, and does not by itself show that the product ended.

## Against the wiki

- [CVA6](https://silentzero.ooo/wiki/systems/cva6.html.md): **extends**. The page lists silicon with CVA6 as not yet in the wiki. By the vendor's description this is such silicon: an Ariane core, Ariane being the former name of CVA6 ([seL4 Microkit: User Manual, v2.3.0](https://silentzero.ooo/wiki/sources/nd-sel4-microkit-user-manual.html.md), cited on [CVA6](https://silentzero.ooo/wiki/systems/cva6.html.md)), in a chip of its own.
- [RISC-V](https://silentzero.ooo/wiki/concepts/risc-v.html.md): **extends** the page's point that the ISA is open while chips need not be. Here an open core sits in a chip whose design is deliberately obscured by logic encryption, as a protection against tampering in production.
- [seL4](https://silentzero.ooo/wiki/systems/sel4.html.md): **touches**. A vendor shipping seL4 in a chip's ROM is a use the page does not list.
- [Root of trust and firmware](https://silentzero.ooo/wiki/design/root-of-trust.html.md): **touches**. The page places silicon in the trusted base as *assumed*. The MiG-V is an attempt to make the chip itself more trustworthy through control of its supply chain, by the vendor's account.

## For Silent Zero

- [Root of trust and firmware](https://silentzero.ooo/wiki/design/root-of-trust.html.md): no change of state. Our reading: this is the nearest example in the wiki of "an operating system's hardware profile as a chip": an open core, a verified kernel stored in the chip, a company controlling fabrication. It is also a warning about how such a chip depends on one company; its page is no longer online, and no source here says what became of it.
- [The kernel](https://silentzero.ooo/wiki/design/kernel.html.md): no change. The page does not say which seL4 build sits in ROM or how it is updated. Our reading: a kernel held only in ROM cannot be patched without a new chip.

## Sources

- [binary verification of seL4 on RISC-V](https://silentzero.ooo/wiki/sources/2021-hensoldt-extended-trustworthiness-binary.html.md)

## Related pages

- [Root of trust and firmware](https://silentzero.ooo/wiki/design/root-of-trust.html.md)
- [The kernel](https://silentzero.ooo/wiki/design/kernel.html.md)
- [RISC-V](https://silentzero.ooo/wiki/concepts/risc-v.html.md)
- [CVA6](https://silentzero.ooo/wiki/systems/cva6.html.md)
- [seL4](https://silentzero.ooo/wiki/systems/sel4.html.md)
- [seL4 Foundation: Verified Configurations](https://silentzero.ooo/wiki/sources/nd-sel4-verified-configurations.html.md)
- [seL4 Microkit: User Manual, v2.3.0](https://silentzero.ooo/wiki/sources/nd-sel4-microkit-user-manual.html.md)
