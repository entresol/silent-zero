# binary verification of seL4 on RISC-V

> Press release on a proof that seL4’s 64-bit RISC-V binary correctly translates its source code; the vendor’s word. report, full text.

Source · HENSOLDT Cyber 2021 · LLM reviewed · updated 2026-12-25 · https://silentzero.ooo/wiki/sources/2021-hensoldt-extended-trustworthiness-binary.html

"Extended Trustworthiness through binary verification of seL4® microkernel on RISC-V® processor architecture", press release of HENSOLDT Cyber GmbH, Taufkirchen, 5 May 2021, as served on 25 December 2026 in the news section of the parent group's site. [Release](https://www.hensoldt.net/news/extended-trustworthiness-through-binary-verification-of-sel4r-microkernel-on-risc-vr-processor-architecture/). Read in full.

## What it shows

- **The announcement.** HENSOLDT Cyber, in partnership with CSIRO, released "an automated tool" for binary verification of the seL4 microkernel on 64-bit RISC-V. The release says HENSOLDT Cyber worked with CSIRO's Data61 to prove mathematically that the binary code of seL4 is a correct translation of its source code.
- **How, in one sentence.** Binary and source are both mapped into a common intermediate language, and their equivalence is then checked with automated theorem provers.
- **Why it matters, by the release.** Binary verification removes the need to trust the compiler, because faults a compiler introduces cannot be found by verifying the source code. The release calls RISC-V the first 64-bit architecture for which binary verification of an operating system has been achieved.
- **The products.** The company's CTO is quoted that the verified seL4 microkernel forms the basis of TRENTOS, "the secure operating system for MiG-V, a RISC-V processor with supply chain security". The release points to the MiG-V product page ([HENSOLDT Cyber: MiG-V, "Made in Germany RISC-V"](https://silentzero.ooo/wiki/sources/nd-hensoldt-mig-v-made.html.md)).
- **The company in 2021.** Founded in 2018, based in Taufkirchen near Munich, part of the HENSOLDT group, over 50 employees; it combines an operating system with hardened hardware.

## How

A press release with quotations from the company, the seL4 Foundation and CSIRO. It names neither a proof artefact nor a configuration or platform, and gives no figures.

## Limits

A careful reader adds:

- **A press release on a proof.** Which seL4 configuration and which compiler and options the binary check covers, the release does not say. The seL4 list of verified configurations, as the wiki read it, lists binary correctness for AArch32 only and does not say whether it exists elsewhere ([seL4 Foundation: Verified Configurations](https://silentzero.ooo/wiki/sources/nd-sel4-verified-configurations.html.md)); this source claims it for RV64 in 2021. A joint announcement by the seL4 Foundation and RISC-V International of the same day exists (riscv.org, 5 May 2021); it is not in the pool and was not read here. Which configuration it covers, and whether it is kept up with later releases, needs the seL4 project's own records, which the wiki has not read.
- **"First fully formally verified core"** is the release's wording for seL4 on a 64-bit processor. It does not mean that the processor was verified; the hardware is assumed in seL4's proofs.
- **Whose work.** The release has HENSOLDT Cyber acting "in partnership with CSIRO" and "working with CSIRO's Data61"; it does not say what each side contributed.
- **Then and now.** The release describes 2021. It says nothing about the products after that.

## Against the wiki

- [Translation validation](https://silentzero.ooo/wiki/concepts/translation-validation.html.md): **extends**. The page describes checking each output of a translator; this release reports such a check for the seL4 binary on RV64, in a vendor's words.
- [Functional correctness](https://silentzero.ooo/wiki/concepts/functional-correctness.html.md), [seL4](https://silentzero.ooo/wiki/systems/sel4.html.md): **extend, open**. Both say binary-level correctness is listed for AArch32, and the list they rely on leaves other architectures open. This release says it was achieved on 64-bit RISC-V in 2021, by a vendor's account; see Limits.
- [CVA6](https://silentzero.ooo/wiki/systems/cva6.html.md): the MiG-V named here is built on Ariane, the former name of CVA6 ([HENSOLDT Cyber: MiG-V, "Made in Germany RISC-V"](https://silentzero.ooo/wiki/sources/nd-hensoldt-mig-v-made.html.md)).

## For Silent Zero

- [The kernel](https://silentzero.ooo/wiki/design/kernel.html.md): no change of state until the RV64 binary result is checked against the seL4 project's own list. If it holds for the configuration Silent Zero uses, it would move the binary from *assumed compiler* to *proved translation* on RISC-V; this release alone does not carry that.
- [Root of trust and firmware](https://silentzero.ooo/wiki/design/root-of-trust.html.md): our reading: the release shows a company pairing a chip with a proved kernel as one product, the model behind the question whether an OS's hardware profile could be a chip.

## Related pages

- [Root of trust and firmware](https://silentzero.ooo/wiki/design/root-of-trust.html.md)
- [The kernel](https://silentzero.ooo/wiki/design/kernel.html.md)
- [Functional correctness](https://silentzero.ooo/wiki/concepts/functional-correctness.html.md)
- [Translation validation](https://silentzero.ooo/wiki/concepts/translation-validation.html.md)
- [CVA6](https://silentzero.ooo/wiki/systems/cva6.html.md)
- [seL4](https://silentzero.ooo/wiki/systems/sel4.html.md)
- [HENSOLDT Cyber: MiG-V, "Made in Germany RISC-V"](https://silentzero.ooo/wiki/sources/nd-hensoldt-mig-v-made.html.md)
- [seL4 Foundation: Verified Configurations](https://silentzero.ooo/wiki/sources/nd-sel4-verified-configurations.html.md)
