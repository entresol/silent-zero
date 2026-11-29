---
type: system
status: reviewed
sources: [nd-apple-boot-apple-silicon, nd-apple-startup-disk-policy]
short: Apple's owner-set secure boot on Mac chips
updated: 2026-11-29
---

# Apple silicon boot

The secure boot of a Mac with Apple silicon: Boot ROM, Low-Level Bootloader, iBoot, with a per-system policy signed by a key inside the Secure Enclave. Both pages are Apple's own documentation ([[nd-apple-boot-apple-silicon]], [[nd-apple-startup-disk-policy]]).

## State, November 2026

- Three policy levels per installed system: Full (software personalised to the CPU by Apple's server), Reduced (global signatures) and Permissive (the Secure Enclave signs boot objects with the policy key after the user authenticates, which can include a custom kernel). Permissive is set only from recoveryOS with command-line tools, and Apple does not support custom kernels ([[nd-apple-startup-disk-policy]]).
- An anti-replay value in storage attached to the Secure Enclave stops an old, weaker policy from being restored ([[nd-apple-boot-apple-silicon]]).
- A foreign kernel loses access to some decryption keys, by design ([[nd-apple-startup-disk-policy]]).

## Licence and code

The pages document behaviour; they give no code, licence or hardware documentation. Our reading: the chain is not open to inspection from these pages. Non-Apple projects for this hardware are not covered by the wiki's sources yet.

## Open questions

- Whether a seL4 or zOS loader could run under Permissive Security, and what hardware documentation exists for the chip.
- Which parts of the chain are verified. Apple's pages say nothing on proofs.
