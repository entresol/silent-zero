# Dasharo: supported hardware

> The Dasharo hardware list: boards, three support tiers, a table of how much smaller the closed part is than the vendor image. report, full text.

Source · LLM reviewed · updated 2026-11-29 · https://silentzero.ooo/wiki/sources/nd-dasharo-overview.html

The "Supported hardware" page of the Dasharo documentation, [docs.dasharo.com](https://docs.dasharo.com/variants/overview/). Snapshot of 2 November 2026, undated. Read in full. It is a list of boards with support tiers and a table of firmware sizes; it says nothing about measured or verified boot.

## What it shows

- **What Dasharo is.** The page calls it an open-source firmware distribution and lists the hardware it supports, in sections for emulation, network appliances, laptops, desktops, workstations and servers.
- **Three support levels.** Community Support, a Support Package and a Pro Package. Examples: QEMU Q35 is community-supported; NovaCustom laptops of the 11th to 14th generation are under the Support Package; the Dell OptiPlex, MSI PRO Z690-A and Z790-P, and the servers Gigabyte MZ33-AR1 and two ASRock Rack boards are under the Pro Package; the Asus KGPE-D16 and Raptor CS Talos II workstations and a Supermicro X11 server are community-supported.
- **Firmware flavours.** The Pro Package for network appliances comes as coreboot with UEFI, coreboot with SeaBIOS or Slim Bootloader with UEFI. A Pro Package for laptops is a transition from coreboot with UEFI to coreboot with Heads.
- **Full builds.** For the MSI PRO B850-P the Pro Package exists only as part of a validated full-build purchase; the board is also listed under Community Support.
- **An openness table.** For each board it compares the Dasharo image with the proprietary one by three differences: closed-source size, data size and empty space (the formula is given). The table has 23 rows, not every listed board. The closed-source difference runs from +0.8% (NovaCustom NV4xME_MB, a larger closed part than the vendor image) through -9.7% (Protectli VP46XX) to -80.2% (ASRock Rack TURIND8UD); the page says -100% would be fully free software. Examples: -28.3% for the MSI MS-7D25, -22.1% for the NovaCustom V540TU.

## How

A vendor documentation page. The openness table comes from the project's own "Openness Score" tool; the page does not say what it counts as closed, and some rows carry data-size differences of several hundred per cent and two of about 166 and 167 million per cent, which it does not explain.

## Limits

The statements are the project's own. In the table, one row shows a larger closed part than the vendor image and none reaches -100%. A careful reader adds that a percentage difference against a vendor image says nothing about what the remaining closed code does, and that support tiers are commercial categories, not assurance levels. The page does not mention TPM use, measured boot or verified boot.

## Against the wiki

- [coreboot](https://silentzero.ooo/wiki/systems/coreboot.html.md): **extends**. the page calls Dasharo an open-source firmware distribution, and most of its package names say coreboot (one says Slim Bootloader). Our reading: the table shows closed code remaining on every row, since none reaches -100%.
- [Heads](https://silentzero.ooo/wiki/systems/heads.html.md): **extends**. The page names a laptop package that moves from coreboot with UEFI to coreboot with Heads.
- [AMD openSIL](https://silentzero.ooo/wiki/systems/amd-opensil.html.md): related. The page lists server boards (Gigabyte MZ33-AR1 and two ASRock Rack boards) and says nothing about openSIL.
- [Root of trust and firmware](https://silentzero.ooo/wiki/design/root-of-trust.html.md), [The bootloader](https://silentzero.ooo/wiki/design/bootloader.html.md): related; no change.

## For Silent Zero

[The bootloader](https://silentzero.ooo/wiki/design/bootloader.html.md) and [Root of trust and firmware](https://silentzero.ooo/wiki/design/root-of-trust.html.md): no change of state. Our reading: it names real boards where coreboot-based firmware is supported today, which matters for an x86-64 hardware profile, but nothing here says whether any of them can start a Multiboot 2 image, and, from the other pages ([Intel Firmware Support Package (FSP)](https://silentzero.ooo/wiki/systems/intel-fsp.html.md), [AMD Platform Security Processor (PSP)](https://silentzero.ooo/wiki/systems/amd-psp.html.md)), vendor code remains on such boards.

## Related pages

- [Root of trust and firmware](https://silentzero.ooo/wiki/design/root-of-trust.html.md)
- [The bootloader](https://silentzero.ooo/wiki/design/bootloader.html.md)
- [AMD openSIL](https://silentzero.ooo/wiki/systems/amd-opensil.html.md)
- [AMD Platform Security Processor (PSP)](https://silentzero.ooo/wiki/systems/amd-psp.html.md)
- [coreboot](https://silentzero.ooo/wiki/systems/coreboot.html.md)
- [Heads](https://silentzero.ooo/wiki/systems/heads.html.md)
- [Intel Firmware Support Package (FSP)](https://silentzero.ooo/wiki/systems/intel-fsp.html.md)
