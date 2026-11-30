# Apple silicon boot

> Apple’s secure boot on Mac chips: a per-system policy signed inside the chip; only Permissive allows a custom kernel, which Apple does not support; the Asahi loader.

System · LLM reviewed · updated 2026-11-30 · 3 sources · https://silentzero.ooo/wiki/systems/apple-silicon-boot.html

The secure boot of a Mac with Apple silicon: Boot ROM, Low-Level Bootloader, iBoot, with a per-system policy signed by a key inside the Secure Enclave. Both pages are Apple's own documentation ([Apple: boot process for a Mac with Apple silicon](https://silentzero.ooo/wiki/sources/nd-apple-boot-apple-silicon.html.md), [Apple: Startup Disk security policy control for a Mac with Apple silicon](https://silentzero.ooo/wiki/sources/nd-apple-startup-disk-policy.html.md)).

## State, November 2026

- Three policy levels per installed system: Full (software personalised to the CPU by Apple's server), Reduced (global signatures) and Permissive (the Secure Enclave signs boot objects with the policy key after the user authenticates, which can include a custom kernel). Permissive is set only from recoveryOS with command-line tools, and Apple does not support custom kernels ([Apple: Startup Disk security policy control for a Mac with Apple silicon](https://silentzero.ooo/wiki/sources/nd-apple-startup-disk-policy.html.md)).
- An anti-replay value in storage attached to the Secure Enclave stops an old, weaker policy from being restored ([Apple: boot process for a Mac with Apple silicon](https://silentzero.ooo/wiki/sources/nd-apple-boot-apple-silicon.html.md)).
- A foreign kernel loses access to some decryption keys, by design ([Apple: Startup Disk security policy control for a Mac with Apple silicon](https://silentzero.ooo/wiki/sources/nd-apple-startup-disk-policy.html.md)).

## A third-party loader

m1n1 is the Asahi Linux project's bootloader for these chips. It starts kernel images, device trees and initramfs images (the README's example is `Image.gz`) that are concatenated into one payload, and is installed into an OS container with Apple's `kmutil configure-boot`. It is MIT-licensed up to version 1.9.9 and GPL version 2 or later from 2.0.0 ([m1n1: the Asahi Linux bootloader for Apple silicon](https://silentzero.ooo/wiki/sources/nd-asahi-m1n1.html.md)). The README does not say which policy level the install needs, so the link to Permissive Security is our reading, not the source's. It does not say whether an seL4 or Microkit image can be a payload.

## Licence and code

Apple's pages document behaviour; they give no code, licence or hardware documentation. Our reading: the chain is not open to inspection from these pages. Of the non-Apple projects for this hardware the wiki covers only m1n1's README.

## Open questions

- Whether an seL4 or Silent Zero loader could run under Permissive Security, or as an m1n1 payload, and what hardware documentation exists for the chip.
- Which parts of the chain are verified. Apple's pages say nothing on proofs.

## Sources

- [Apple: boot process for a Mac with Apple silicon](https://silentzero.ooo/wiki/sources/nd-apple-boot-apple-silicon.html.md)
- [Apple: Startup Disk security policy control for a Mac with Apple silicon](https://silentzero.ooo/wiki/sources/nd-apple-startup-disk-policy.html.md)
- [m1n1: the Asahi Linux bootloader for Apple silicon](https://silentzero.ooo/wiki/sources/nd-asahi-m1n1.html.md)

## Related pages

- [Root of trust and firmware](https://silentzero.ooo/wiki/design/root-of-trust.html.md)
- [The bootloader](https://silentzero.ooo/wiki/design/bootloader.html.md)
