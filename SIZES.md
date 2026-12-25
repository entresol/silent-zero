# Sizes

Every part of Silent Zero, in bytes. Every byte has to earn its place, so the count is kept here, next to the code, and
renewed with every change to a part: `python3 -I slice/sizes.py` builds everything and rewrites this file,
`--check` says whether it is still true.

Counted on 2026-12-25 at commit `c8cf99c`: release configuration, RISC-V 64 (`rv64imac` for the loader,
`rv64imafdc` for the protection domains), riscv-none-elf-gcc (xPack GNU RISC-V Embedded GCC arm64) 15.2.0, seL4 Microkit 2.4.0, QEMU's `virt` machine. Code is `text`
(instructions and constants), data is initialised memory, BSS is memory that starts as zeros.

## What we wrote

| Part | What it is | Source lines | Code | Data | BSS |
|---|---|---:|---:|---:|---:|
| zOS loader | checks the image, draws the screen, starts Microkit's loader | 454 | 7,821 | 0 | 0 |
| control | the loop: the last word over every setpoint | 130 | 2,759 | 16 | 240 |
| broker | grants and ends leases | 138 | 3,781 | 40 | 184 |
| agent | test agent, untrusted | 190 | 4,247 | 32 | 152 |
| plant | simulated joint, for the tests only | 57 | 2,059 | 8 | 160 |
| inspector | shows the running system on the display; reads only | 288 | 12,317 | 16 | 400 |
| **together** | | **1,257** | **32,984** | **112** | **1,136** |

The parts that carry the safety argument, the loader, the broker and the loop, hold 14,361 bytes of code; agent and plant
are the scenery of the tests, and the inspector, built for size (`-Os`), is the window onto it all; 4,927 bytes of its
code are glyph tables, and it draws with the loader's `splash/draw.h`, whose lines count with the loader. Not counted above: the headers the protection domains share (`slice/include/`,
222 lines), the generator of the inspector's table
(`slice/gen_system.py`, 34 lines), the glyph tables (`splash/glyphs.h`, `slice/include/inspector_glyphs.h`, data, part of
the code figures) and the system description (`slice/slice.system`, 83 lines).

## What we use, and the whole image

| Part | What it is | Code | Data | BSS |
|---|---|---:|---:|---:|
| seL4 kernel | MCS, release | 50,784 | 4,976 | 91,492 |
| CapDL initialiser | sets the system up from its description | 95,328 | 64 | 65,600 |
| monitor | reports faults of the protection domains | 4,773 | 8 | 8,720 |
| Microkit loader | copies kernel and system into place | 1,751 | 8 | 20,480 |
| **image** | `slice/build-release/loader.img`, what the zOS loader checks and starts | | | **438,176 bytes** |

Runs of at least 4 KiB of zeros in the image: 185,882 bytes, 42 % of it; the
two largest are 91,492 and 65,605 bytes.

## What the figures say

The largest single part is not the kernel but Microkit's initialiser, with almost twice the kernel's code; it runs once
at start-up, to build the system from its description. Our own parts are small beside both.

The image carries zeros. Microkit's loader copies each part of the system to its place as a whole, including its BSS,
so that memory travels as bytes: the two largest runs of zeros match the BSS of the kernel and of the initialiser to
within a few bytes. They could be cleared at start-up instead of being carried; whether that pays depends on whether
we keep Microkit's image format. The loader's README counts the loader by source file (`loader/README.md`, "Size").
