# Apple: Startup Disk security policy control for a Mac with Apple silicon

> Apple’s three policy levels (Full, Reduced, Permissive) and what Permissive allows. report, full text.

Source · LLM reviewed · updated 2026-11-29 · https://silentzero.ooo/wiki/sources/nd-apple-startup-disk-policy.html

Apple Platform Security guide, ["Startup Disk security policy control for a Mac with Apple silicon"](https://support.apple.com/guide/security/startup-disk-security-policy-control-sec7d92dc49f/web). Snapshot of 2 November 2026, undated. Read in full (one page). Apple's own account.

## What it shows

- **Policy per installed system.** Security policies are kept for each installed operating system, so several macOS versions with different policies can live on one Mac.
- **Who changes it.** Changes that would significantly degrade security or make the system easier to compromise need the user in recoveryOS, reached by holding the power button, so that malware cannot start them. The page says that such a Mac needs and supports no firmware password.
- **Full Security (default).** At install, macOS asks Apple's signing server for a "personalized" signature that includes an ID unique to that CPU; the Boot ROM and LLB then check that the signature was made for this Mac. Apple says the online server rejects signatures for anything but the latest security epoch, which it presents as better rollback protection than global signatures.
- **Reduced Security.** Uses global signatures that work on any Mac, so it gives no rollback protection by itself; it is needed for older macOS versions and third-party kernel extensions, which are merged into the Auxiliary Kernel Collection whose hash is in the policy and need a restart.
- **Permissive Security.** For users who accept much weaker security. The page says signature verification still runs along the whole chain, and the setting "provides an architectural capability for running an arbitrary fully untrusted operating system kernel"; when one is loaded, some decryption keys become unavailable, designed to keep it from the data of trusted systems. "Apple doesn't provide or support custom XNU kernels." It can be set only by command-line tools in recoveryOS, not in Startup Security Utility, and turning off System Integrity Protection requires it. The policy store for SIP moved from NVRAM into the policy.
- **External media.** A system on external media first has to be personalized by an authenticated restart from recoveryOS, which creates a policy file on the internal drive; so booting from it is enabled per system.

## How

Documentation; no test or proof.

## Limits

Apple's words, undated. The page also says the Secure Enclave signs the accepted boot objects with the policy key, after the user has authenticated. The page speaks of an "architectural capability", not of a tested or supported path for a foreign kernel; how well a non-Apple kernel can run, and what hardware documentation exists for it, is not on the page. Our reading: "fully untrusted" describes how the chip treats the kernel, and says nothing about whether the machine is a good target.

## Against the wiki

- [Verified boot](https://silentzero.ooo/wiki/concepts/verified-boot.html.md), [The bootloader](https://silentzero.ooo/wiki/design/bootloader.html.md), [Root of trust and firmware](https://silentzero.ooo/wiki/design/root-of-trust.html.md): **extends**; see [Apple silicon boot](https://silentzero.ooo/wiki/systems/apple-silicon-boot.html.md).

## For Silent Zero

[The bootloader](https://silentzero.ooo/wiki/design/bootloader.html.md): no change of state. Our reading: this is the page that matters for Apple hardware. A custom kernel needs Permissive Security, a command-line step in recoveryOS, and loses some decryption keys; Apple does not support it. Whether any seL4 port boots there is not answered by this source.

## Related pages

- [Root of trust and firmware](https://silentzero.ooo/wiki/design/root-of-trust.html.md)
- [The bootloader](https://silentzero.ooo/wiki/design/bootloader.html.md)
- [Verified boot](https://silentzero.ooo/wiki/concepts/verified-boot.html.md)
- [Apple silicon boot](https://silentzero.ooo/wiki/systems/apple-silicon-boot.html.md)
