# TCG PC Client Platform Firmware Profile, version 1.06 revision 52

> The TCG PC firmware profile 1.06 r52: immutable SRTM, measure before handover, the PCR table. report, partial text.

Source · LLM reviewed · updated 2026-11-30 · https://silentzero.ooo/wiki/sources/2023-tcg-pc-client-firmware-profile.html

Trusted Computing Group, ["TCG PC Client Platform Firmware Profile Specification"](https://trustedcomputinggroup.org/resource/pc-client-specific-platform-firmware-profile-specification/), Level 00, Version 1.06, Revision 52, Family "2.0". The title page is dated 4 December 2023 and marks it PUBLISHED. Read in part: the front matter, the concepts of Section 2, Section 3 (roots of trust, integrity collection, PCR usage) and the contents list. The event-log structures (Section 10), the SPDM measurement material, the maintenance sections and the later parts were not read; no claim below rests on them. Whether TCG has published a newer version was not checked.

## What it shows

- **Scope.** It defines what PC firmware measures into which TPM registers and how it logs this. A platform that claims adherence needs a TPM 2.0 (library revision 1.38 or later) and the PC Client platform TPM profile (front matter, "TPM dependencies and requirements").
- **The root.** The Static Root of Trust for Measurement (SRTM) must be an immutable part of the platform's initialisation code that "cannot be changed except by manufacturer-controlled means"; a host reset must start execution inside it (§3.2.2, §3.2.3). One example architecture is a firmware boot block as the SRTM, with the UEFI firmware as a measured, independently updatable component (§3.2.3.1).
- **Chain.** Before an entity hands control to another within the SRTM environment, it must measure the next one (§3.2.4). The goal is an unbroken chain of measurements from reset through the OS boot manager (§3.2.1, §3.3).
- **PCR layout.** Table 1 (§3.3.4): PCR 0 for the SRTM, BIOS, host platform extensions and embedded option ROMs; 1 host configuration; 2 UEFI driver and application code; 3 their configuration and data; 4 boot manager code and boot attempts; 5 boot manager configuration and the partition table; 6 manufacturer-specific; 7 Secure Boot policy; 8 to 15 for the static OS; 16 debug; 23 application support. Indices not in the table are not allowed.
- **Log.** Each extension of a PCR creates an entry in the TCG event log, so a challenger can see how the final values were built (§3.3.4). Firmware must measure into every enabled PCR bank (§3.3.4).
- **Failure and opt-out.** If a measurement into PCR 0 cannot be made, none of the other SRTM PCR values can be trusted (§3.3.4.1). The platform may let an operator switch measurement off, in which case the TPM must be disabled and no log entries made (§3.3, informative).
- **Other cores.** A non-host platform, a separate execution environment such as a server management controller, must not prevent measuring and reporting the true platform state (§2.2.5). The dynamic root of trust (DRTM) is a separate chain with no direct dependence on the SRTM chain; implementations may create one, and it should then be stated in the platform certificate (§2.2.13).

## How

A specification: requirements ("MUST", "SHALL") and informative comments. It reports no test, proof or measurement. Its model is a UEFI platform (Figures 4 to 6 of §3.3.3).

## Limits

It states what firmware must record, not that the record is true. The trust rests on the SRTM staying unchanged, and in the parts read the text leaves how the SRTM is protected to the manufacturer; the maintenance sections (§5.2, §5.3), which the SRTM clause points to, were not read. A careful reader adds that a PCR value says nothing until someone compares it with an expected value, which the specification names as the challenger's work (§2.2.2). It does not mention coreboot, seL4 or any open-source firmware; in the parts read, the UEFI-centred PCR table does not say how a non-UEFI platform maps to it.

## Against the wiki

- [Measured boot](https://silentzero.ooo/wiki/concepts/measured-boot.html.md): **extends**. The wiki's concept page describes measured boot in general and via coreboot's documentation; this is the standard layer for PC firmware.
- [coreboot](https://silentzero.ooo/wiki/systems/coreboot.html.md): **raises a difference**. Coreboot's own documentation is another source ([coreboot: measured boot](https://silentzero.ooo/wiki/sources/nd-coreboot-measured-boot.html.md)). It says that PCRs 0 to 15 are SRTM registers, that 0 to 7 are reserved for firmware and that PCRs 4 to 7 stay empty. By default it measures its stages and blobs into PCR 2 and runtime data into PCR 3, and with its Chrome OS setting it uses its own, non-standard layout. This profile puts the SRTM into PCR 0 and UEFI code into PCR 2. Our reading: a verifier written for this profile's layout would read coreboot's default PCRs differently; neither source says how the two are reconciled.
- [Root of trust and firmware](https://silentzero.ooo/wiki/design/root-of-trust.html.md): **extends** with the PC row: the immutable SRTM, with the manufacturer-controlled update path, is the profile's version of "where trust starts".

## For Silent Zero

[The bootloader](https://silentzero.ooo/wiki/design/bootloader.html.md) and [Root of trust and firmware](https://silentzero.ooo/wiki/design/root-of-trust.html.md): no change of state. Our reading: a standard verifier would expect this table's layout if the Silent Zero loader ever reports measurements into a TPM on a PC. The paper does not specify this.

## Related pages

- [Root of trust and firmware](https://silentzero.ooo/wiki/design/root-of-trust.html.md)
- [The bootloader](https://silentzero.ooo/wiki/design/bootloader.html.md)
- [Measured boot](https://silentzero.ooo/wiki/concepts/measured-boot.html.md)
- [coreboot](https://silentzero.ooo/wiki/systems/coreboot.html.md)
- [coreboot: measured boot](https://silentzero.ooo/wiki/sources/nd-coreboot-measured-boot.html.md)
