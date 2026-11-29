# Apple: boot process for a Mac with Apple silicon

> Apple’s account of the Mac boot chain: Boot ROM, LLB, iBoot, a Secure-Enclave-signed policy with an anti-replay value. report, full text.

Source · LLM reviewed · updated 2026-11-29 · https://silentzero.ooo/wiki/sources/nd-apple-boot-apple-silicon.html

Apple Platform Security guide, ["Boot process for a Mac with Apple silicon"](https://support.apple.com/guide/security/boot-process-for-a-mac-with-apple-silicon-secac71d5623/web). Snapshot of 2 November 2026, undated. Read in full (one page). It is Apple's own account; nobody outside Apple is cited.

## What it shows

- **The chain.** The chip runs the Boot ROM first. The Low-Level Bootloader (LLB) checks and loads firmware for the on-chip cores (storage, display, system management, Thunderbolt) and loads the LocalPolicy. Then iBoot loads the macOS-paired firmware, checks the root hash of the signed system volume and, if the policy asks for an Auxiliary Kernel Collection, its signature and hash; if that collection is missing, boot goes on without it.
- **The LocalPolicy.** It records the boot and runtime security choices. It has the format of the other boot objects but is signed by a key that exists only inside that computer's Secure Enclave, not by an Apple server.
- **Rollback of policy.** LLB compares an anti-replay value in the policy with one in the Secure Enclave's storage, so an old, weaker policy cannot be put back after security was raised.
- **Three levels.** Full Security boots only software known to be the latest at install time. Reduced Security trusts "global" signatures bundled with the system, which allows older macOS versions and is the level required to boot kernel extensions. Permissive Security behaves like Reduced and additionally lets iBoot accept some boot objects signed by the Secure Enclave with the policy key, a level that, in the page's words, supports users building, signing and booting their own custom XNU kernels.
- **Failure.** A signature error sends the machine to recoveryOS, which offers repair options.

## How

Documentation. It reports no test, proof or measurement.

## Limits

The page describes intended behaviour in Apple's words and is undated. It does not say which code is verified or open, nor how the Boot ROM is protected. A careful reader adds that the page speaks of users, and the choice of level lies with a user, not with the vendor alone. Note that the paper's loader has no configuration (Section 3), so the parallel is to the wiki's reading on [Root of trust and firmware](https://silentzero.ooo/wiki/design/root-of-trust.html.md), not to the paper.

## Against the wiki

- [Verified boot](https://silentzero.ooo/wiki/concepts/verified-boot.html.md), [Measured boot](https://silentzero.ooo/wiki/concepts/measured-boot.html.md): **extends**. A third pattern: a chain checked at every step, with the owner's choice recorded in a policy that is signed by a key inside the chip, and an anti-replay value kept in storage attached to the Secure Enclave. Our reading: it checks and enforces; nothing on the page says that it measures into a log.
- [The bootloader](https://silentzero.ooo/wiki/design/bootloader.html.md), [Root of trust and firmware](https://silentzero.ooo/wiki/design/root-of-trust.html.md): **extends**; see [Apple silicon boot](https://silentzero.ooo/wiki/systems/apple-silicon-boot.html.md).

## For Silent Zero

[The bootloader](https://silentzero.ooo/wiki/design/bootloader.html.md) and [Root of trust and firmware](https://silentzero.ooo/wiki/design/root-of-trust.html.md): no change of state. Our reading: the policy-per-system idea and the anti-replay value are a worked example of the wiki's own reading on [Root of trust and firmware](https://silentzero.ooo/wiki/design/root-of-trust.html.md), that the owner and not only the vendor control what is trusted; the paper does not ask for this.

## Related pages

- [Root of trust and firmware](https://silentzero.ooo/wiki/design/root-of-trust.html.md)
- [The bootloader](https://silentzero.ooo/wiki/design/bootloader.html.md)
- [Measured boot](https://silentzero.ooo/wiki/concepts/measured-boot.html.md)
- [Verified boot](https://silentzero.ooo/wiki/concepts/verified-boot.html.md)
- [Apple silicon boot](https://silentzero.ooo/wiki/systems/apple-silicon-boot.html.md)
