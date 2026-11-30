# m1n1: the Asahi Linux bootloader for Apple silicon

> The m1n1 README: Asahi’s bootloader for Apple silicon, payloads by concatenation, MIT then GPL; nothing on security. report, full text.

Source · LLM reviewed · updated 2026-11-30 · https://silentzero.ooo/wiki/sources/nd-asahi-m1n1.html

README of the project's repository, [AsahiLinux/m1n1](https://github.com/AsahiLinux/m1n1). Snapshot of 2 November 2026, undated. Read in full (one page); the linked project wiki, which the README names for usage, was not read. It is the project's own account.

## What it shows

- **What it is.** The README calls m1n1 "a bootloader and experimentation playground for Apple Silicon".
- **Payloads.** It runs payloads that are joined by simple concatenation: kernel images ("or compatible"; the README's example is `Image.gz`; compressed, or last in the file), device-tree blobs (compressed or not) and initramfs cpio images (compressed). The supported compression formats are gzip and xz.
- **Installing.** On a macOS OS container older than 12.1 the user installs `m1n1.macho`; from 12.1 on, `m1n1.bin` with raw-entry options. Both go through Apple's `kmutil configure-boot`, with the path of an OS volume.
- **Build.** A cross-compiler for `aarch64-linux-gnu` (or a native one) and the Rust target `aarch64-unknown-none-softfloat`; a container set-up is offered.
- **Licence.** MIT up to version 1.9.9, whose code stays under that licence; from 2.0.0 GNU GPL version 2 or later, and later code exclusively under the GPL. The README lists embedded third-party code, among it portions of Arm's trusted firmware (BSD), libfdt, minlzma, tinf and dlmalloc.

## How

Documentation of a build and install procedure. It reports no test, proof or measurement.

## Limits

The README says nothing on security: not on the Boot ROM, the LocalPolicy, the Secure Enclave or any boot-time check, and it lists no supported chips; its one payload example names a device tree for a specific machine (`apple-j274.dtb`). It does not say what a payload may be beyond kernel images, device trees and initramfs images. A careful reader adds that the page is a build and install note, not a design document.

## Against the wiki

- [Apple silicon boot](https://silentzero.ooo/wiki/systems/apple-silicon-boot.html.md): **extends**. The two Apple pages describe the chain and the policy; this README shows the third-party loader that is installed into an OS container with Apple's own tool. Our reading: the README does not name the policy level this requires, so the link to Permissive Security is not established by this source.
- [The bootloader](https://silentzero.ooo/wiki/design/bootloader.html.md): **extends** the platform row for Apple silicon with an existing loader that starts kernel images. Whether it can start an seL4 or Microkit image is not stated.

## For Silent Zero

[The bootloader](https://silentzero.ooo/wiki/design/bootloader.html.md) and [Root of trust and firmware](https://silentzero.ooo/wiki/design/root-of-trust.html.md): no change of state. The open question on [Apple silicon boot](https://silentzero.ooo/wiki/systems/apple-silicon-boot.html.md) stays open: what a payload may be, and which hardware documentation exists.

## Related pages

- [Root of trust and firmware](https://silentzero.ooo/wiki/design/root-of-trust.html.md)
- [The bootloader](https://silentzero.ooo/wiki/design/bootloader.html.md)
- [Apple silicon boot](https://silentzero.ooo/wiki/systems/apple-silicon-boot.html.md)
