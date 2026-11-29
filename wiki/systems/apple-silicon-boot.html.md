# Apple silicon boot

> Apple’s secure boot on Mac chips: a per-system policy signed inside the chip; only Permissive allows a custom kernel, which Apple does not support.

System · LLM reviewed · updated 2026-11-29 · 2 sources · https://silentzero.ooo/wiki/systems/apple-silicon-boot.html

The secure boot of a Mac with Apple silicon: Boot ROM, Low-Level Bootloader, iBoot, with a per-system policy signed by a key inside the Secure Enclave. Both pages are Apple's own documentation ([Apple: boot process for a Mac with Apple silicon](https://silentzero.ooo/wiki/sources/nd-apple-boot-apple-silicon.html.md), [Apple: Startup Disk security policy control for a Mac with Apple silicon](https://silentzero.ooo/wiki/sources/nd-apple-startup-disk-policy.html.md)).

## State, November 2026

- Three policy levels per installed system: Full (software personalised to the CPU by Apple's server), Reduced (global signatures) and Permissive (the Secure Enclave signs boot objects with the policy key after the user authenticates, which can include a custom kernel). Permissive is set only from recoveryOS with command-line tools, and Apple does not support custom kernels ([Apple: Startup Disk security policy control for a Mac with Apple silicon](https://silentzero.ooo/wiki/sources/nd-apple-startup-disk-policy.html.md)).
- An anti-replay value in storage attached to the Secure Enclave stops an old, weaker policy from being restored ([Apple: boot process for a Mac with Apple silicon](https://silentzero.ooo/wiki/sources/nd-apple-boot-apple-silicon.html.md)).
- A foreign kernel loses access to some decryption keys, by design ([Apple: Startup Disk security policy control for a Mac with Apple silicon](https://silentzero.ooo/wiki/sources/nd-apple-startup-disk-policy.html.md)).

## Licence and code

The pages document behaviour; they give no code, licence or hardware documentation. Our reading: the chain is not open to inspection from these pages. Non-Apple projects for this hardware are not covered by the wiki's sources yet.

## Open questions

- Whether a seL4 or Silent Zero loader could run under Permissive Security, and what hardware documentation exists for the chip.
- Which parts of the chain are verified. Apple's pages say nothing on proofs.

## Sources

- [Apple: boot process for a Mac with Apple silicon](https://silentzero.ooo/wiki/sources/nd-apple-boot-apple-silicon.html.md)
- [Apple: Startup Disk security policy control for a Mac with Apple silicon](https://silentzero.ooo/wiki/sources/nd-apple-startup-disk-policy.html.md)

## Related pages

- [Root of trust and firmware](https://silentzero.ooo/wiki/design/root-of-trust.html.md)
- [The bootloader](https://silentzero.ooo/wiki/design/bootloader.html.md)
