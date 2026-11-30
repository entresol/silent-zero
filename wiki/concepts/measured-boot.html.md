# Measured boot

> Each stage records what runs next; TPM and DICE; a verified DICE implementation; the TCG’s PC layout.

Concept · LLM reviewed · updated 2026-11-30 · 5 sources · https://silentzero.ooo/wiki/concepts/measured-boot.html

Each boot stage records a hash of the next before handing over, so that afterwards someone can check what ran ([coreboot: measured boot](https://silentzero.ooo/wiki/sources/nd-coreboot-measured-boot.html.md); [DICE\*, a Formally Verified Implementation of DICE Measured Boot](https://silentzero.ooo/wiki/sources/2021-tao-dice-formally-verified.html.md), §1). Our reading: measurement alone, as in coreboot's TPM chain, stops nothing from running; its value lies in the record being checked. Some designs combine it with verification; DICE does both.

## Two designs

- **With a TPM.** Measurements are extended into TPM registers. In coreboot the first measurement is taken by its own boot block, a root "rooted in software"; Intel Boot Guard and AMD Hardware Validated Boot move typically the *verification* root into hardware, and Boot Guard's measurement mode was never deployed ([coreboot: measured boot](https://silentzero.ooo/wiki/sources/nd-coreboot-measured-boot.html.md)).
- **With DICE.** A hardware engine first authenticates the next layer by signature, then derives an identity from a device secret and the hash of the next layer, then locks the secret; each layer derives its keys from that identity, so any firmware change changes the keys. It needs less hardware than a TPM ([DICE\*, a Formally Verified Implementation of DICE Measured Boot](https://silentzero.ooo/wiki/sources/2021-tao-dice-formally-verified.html.md), §1, §2). Caliptra provides such a measurement root inside data-centre SoCs ([Caliptra](https://silentzero.ooo/wiki/sources/nd-caliptra.html.md)).

## The PC profile

For PC firmware the Trusted Computing Group fixes the layout. The profile requires the static root of trust for measurement to be immutable except by manufacturer-controlled means, makes each stage measure the next before it hands over, assigns PCRs 0 to 7 to firmware and boot-manager uses (PCR 7 holds the Secure Boot policy) and logs each extension in an event log ([TCG PC Client Platform Firmware Profile, version 1.06 revision 52](https://silentzero.ooo/wiki/sources/2023-tcg-pc-client-firmware-profile.html.md), §3.2 and §3.3.4; the page's reading is partial). Coreboot's documentation describes a different default layout, with its stages in PCR 2 ([coreboot: measured boot](https://silentzero.ooo/wiki/sources/nd-coreboot-measured-boot.html.md)); how a verifier reconciles the two is not stated in either source.

## State, October 2026

DICE's engine and first layer have a verified implementation: memory safe, functionally correct and free of secret-dependent branches and memory accesses at the level of the generated C, with the compiler and about 850 lines of platform code trusted; it runs on an STM32 microcontroller ([DICE\*, a Formally Verified Implementation of DICE Measured Boot](https://silentzero.ooo/wiki/sources/2021-tao-dice-formally-verified.html.md)). A first-stage RISC-V measurement root that signs what it loads has a partial proof against instruction semantics ([Towards a Verified First-Stage Bootloader in Coq](https://silentzero.ooo/wiki/sources/2020-straznickas-verified-first-stage.html.md)).

## Open questions

- Where the Silent Zero loader's measurement is recorded, if anywhere beyond its screen, and who checks it. See [The bootloader](https://silentzero.ooo/wiki/design/bootloader.html.md).

## Sources

- [Caliptra](https://silentzero.ooo/wiki/sources/nd-caliptra.html.md)
- [coreboot: measured boot](https://silentzero.ooo/wiki/sources/nd-coreboot-measured-boot.html.md)
- [DICE\*, a Formally Verified Implementation of DICE Measured Boot](https://silentzero.ooo/wiki/sources/2021-tao-dice-formally-verified.html.md)
- [TCG PC Client Platform Firmware Profile, version 1.06 revision 52](https://silentzero.ooo/wiki/sources/2023-tcg-pc-client-firmware-profile.html.md)
- [Towards a Verified First-Stage Bootloader in Coq](https://silentzero.ooo/wiki/sources/2020-straznickas-verified-first-stage.html.md)

## Related pages

- [Root of trust and firmware](https://silentzero.ooo/wiki/design/root-of-trust.html.md)
- [The bootloader](https://silentzero.ooo/wiki/design/bootloader.html.md)
- [Verified boot](https://silentzero.ooo/wiki/concepts/verified-boot.html.md)
- [coreboot](https://silentzero.ooo/wiki/systems/coreboot.html.md)
- [Apple: boot process for a Mac with Apple silicon](https://silentzero.ooo/wiki/sources/nd-apple-boot-apple-silicon.html.md)
