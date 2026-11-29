# Heads

> Coreboot plus a Linux payload that measures into a TPM and checks boot files signed with the user’s keys; tamper-evident, not tamper-proof.

System · LLM reviewed · updated 2026-11-29 · 2 sources · https://silentzero.ooo/wiki/systems/heads.html

Open-source firmware for laptops and servers that puts a Linux payload into the coreboot ROM, measures each boot step into a TPM and checks signed boot files with keys the user holds ([Heads: the project wiki's overview](https://silentzero.ooo/wiki/sources/nd-heads.html.md)). According to a summary of a 2020 talk on the project's wiki, it is tamper-evident, not tamper-proof: it detects tampering and alerts the user instead of blocking, and the signing keys are the user's.

## State, November 2026

The project wiki lists boards from several makers, among them ThinkPads, MSI PRO Z690 and Z790, NovaCustom and Nitropad ([Heads: the project wiki's overview](https://silentzero.ooo/wiki/sources/nd-heads.html.md)). It is a payload of [coreboot](https://silentzero.ooo/wiki/systems/coreboot.html.md); the closed Intel parts beneath it are measured, not replaced. A summary of a 2024 design session calls re-signing after each kernel update the central usability problem and says it blocks mainstream adoption. The page calls Heads and its wiki free and open source and links its GitHub repository; it gives no release, version or licence text, so the licence is not covered by the wiki's sources.

The Dasharo documentation lists a laptop package that moves from coreboot with UEFI to coreboot with Heads ([Dasharo: supported hardware](https://silentzero.ooo/wiki/sources/nd-dasharo-overview.html.md)).

## Open questions

- Whether Heads' checks could govern a signed static image instead of a Linux kernel, and what Heads would measure then. See [The bootloader](https://silentzero.ooo/wiki/design/bootloader.html.md).

## Sources

- [Dasharo: supported hardware](https://silentzero.ooo/wiki/sources/nd-dasharo-overview.html.md)
- [Heads: the project wiki's overview](https://silentzero.ooo/wiki/sources/nd-heads.html.md)

## Related pages

- [The bootloader](https://silentzero.ooo/wiki/design/bootloader.html.md)
- [coreboot](https://silentzero.ooo/wiki/systems/coreboot.html.md)
