# CVA6

> Open 64-bit RISC-V core whose design lets latency bounds be proved; fence.t prototype; MiG-V, a chip with one Ariane core and seL4 in ROM, from an archived vendor page.

System · LLM reviewed · updated 2026-12-25 · 9 sources · https://silentzero.ooo/wiki/systems/cva6.html

An open-source 64-bit RISC-V application core, also known as Ariane, developed at ETH Zürich ([WCET analysis of seL4](https://silentzero.ooo/wiki/sources/nd-trustworthy-wcet-worst-case.html.md)) and documented today by the Open Hardware Foundation ([Resurrecting seL4's WCET Analysis](https://silentzero.ooo/wiki/sources/2026-sillitoe-resurrecting-sel4-wcet.html.md), ref. 10). Its SystemVerilog source is public.

## Why it matters for timing

Because the design is open, latency bounds per functional unit can be derived from the design itself instead of being taken from a vendor's documentation. The Trustworthy Systems group named open RISC-V cores as its hope for resurrecting seL4's WCET analysis, with CVA6 as the example ([WCET analysis of seL4](https://silentzero.ooo/wiki/sources/nd-trustworthy-wcet-worst-case.html.md)). Its method takes two steps. It first simulates each functional unit with random inputs to find a candidate bound, and then tries to prove that bound with the model checker SymbiYosys. When the proof fails, the authors either tighten the assumptions of the test harness or raise the bound. Our reading: a bound proved under tighter assumptions holds only under them. The authors expect to finish in the first quarter of 2027 ([Resurrecting seL4's WCET Analysis](https://silentzero.ooo/wiki/sources/2026-sillitoe-resurrecting-sel4-wcet.html.md), §5.2).

Our reading: a proof against the design covers the design; a chip or FPGA built from it is assumed to match.

## Why it matters for timing channels

On CVA6 a custom instruction, `fence.t`, resets all non-architectural state on a context switch. In an FPGA prototype it closed every measured on-core timing channel, at under 1 per cent slowdown with a context switch every 10 million cycles, equivalent to 10 ms at 1 GHz ([Systematic Prevention of On-Core Timing Channels](https://silentzero.ooo/wiki/sources/2022-wistoff-systematic-prevention-core.html.md)). The same group carried the idea to the out-of-order OpenC910 in `fence.t.s` ([fence.t.s for out-of-order cores](https://silentzero.ooo/wiki/sources/2024-wistoff-fence-t-s.html.md)). See [Time protection](https://silentzero.ooo/wiki/concepts/time-protection.html.md).

## Boards

Microkit supports CVA6 on the Digilent Genesys2 FPGA board ([seL4 Microkit: User Manual, v2.3.0](https://silentzero.ooo/wiki/sources/nd-sel4-microkit-user-manual.html.md)); seL4's verified configurations include Ariane ([seL4 Foundation: Verified Configurations](https://silentzero.ooo/wiki/sources/nd-sel4-verified-configurations.html.md)), which the Microkit manual calls the former name of CVA6 ([seL4 Microkit: User Manual, v2.3.0](https://silentzero.ooo/wiki/sources/nd-sel4-microkit-user-manual.html.md)). Since seL4 release 17.0.0, `ariane` is among the RISC-V platforms with a C-level proof, without MCS ([release 17.0.0](https://silentzero.ooo/wiki/sources/2026-sel4-release-17.html.md)).

## Silicon

HENSOLDT Cyber described MiG-V as a RISC-V processor with one 64-bit Ariane core at 240 MHz, logic-encrypted against hardware Trojans, with seL4 in its internal ROM; the product page is read from an archived copy of January 2022, and the vendor's site no longer serves it ([HENSOLDT Cyber: MiG-V, "Made in Germany RISC-V"](https://silentzero.ooo/wiki/sources/nd-hensoldt-mig-v-made.html.md)). Whether the chip is still offered is not stated in any source here. A 2021 press release of the same company names TRENTOS, built on seL4, as the operating system for MiG-V, and reports a proof that the seL4 binary on 64-bit RISC-V correctly translates its source code, work with CSIRO's Data61 ([binary verification of seL4 on RISC-V](https://silentzero.ooo/wiki/sources/2021-hensoldt-extended-trustworthiness-binary.html.md)).

## Not yet in the wiki

Licence.

## Sources

- [binary verification of seL4 on RISC-V](https://silentzero.ooo/wiki/sources/2021-hensoldt-extended-trustworthiness-binary.html.md)
- [fence.t.s for out-of-order cores](https://silentzero.ooo/wiki/sources/2024-wistoff-fence-t-s.html.md)
- [HENSOLDT Cyber: MiG-V, "Made in Germany RISC-V"](https://silentzero.ooo/wiki/sources/nd-hensoldt-mig-v-made.html.md)
- [release 17.0.0](https://silentzero.ooo/wiki/sources/2026-sel4-release-17.html.md)
- [Resurrecting seL4's WCET Analysis](https://silentzero.ooo/wiki/sources/2026-sillitoe-resurrecting-sel4-wcet.html.md)
- [seL4 Foundation: Verified Configurations](https://silentzero.ooo/wiki/sources/nd-sel4-verified-configurations.html.md)
- [seL4 Microkit: User Manual, v2.3.0](https://silentzero.ooo/wiki/sources/nd-sel4-microkit-user-manual.html.md)
- [Systematic Prevention of On-Core Timing Channels](https://silentzero.ooo/wiki/sources/2022-wistoff-systematic-prevention-core.html.md)
- [WCET analysis of seL4](https://silentzero.ooo/wiki/sources/nd-trustworthy-wcet-worst-case.html.md)

## Related pages

- [RISC-V](https://silentzero.ooo/wiki/concepts/risc-v.html.md)
- [Time protection](https://silentzero.ooo/wiki/concepts/time-protection.html.md)
- [WCET analysis](https://silentzero.ooo/wiki/concepts/wcet-analysis.html.md)
- [Formalising device protocols for sDDF driver verification](https://silentzero.ooo/wiki/sources/2026-murphy-formalising-device-protocols.html.md)
- [MachCSL, the xv6 kernel proved on RISC-V with AI agents](https://silentzero.ooo/wiki/sources/2026-kaashoek-extending-concurrent-separation.html.md)
