#!/usr/bin/env python3
# SPDX-License-Identifier: BSD-2-Clause
"""Counts every part of the system in bytes and writes ../SIZES.md.

Builds the slice in the release configuration (build-release/) and the loader in front of it (../loader, make chain),
then reads code, data and BSS of each ELF with `size`, and the whole image. BSS is memory that starts as zeros; the
script also counts the runs of at least 4 KiB of zeros in the image, which is where such memory is carried as bytes.

  python3 -I sizes.py           build, count, rewrite ../SIZES.md
  python3 -I sizes.py --check   build, count, exit 1 if ../SIZES.md holds other figures"""
import re, subprocess, sys
from datetime import date
from pathlib import Path

HERE = Path(__file__).resolve().parent
ROOT = HERE.parent
CROSS = HERE / "deps" / "riscv-gcc" / "bin" / "riscv-none-elf-"
SDK_ELF = HERE / "deps" / "microkit-sdk" / "board" / "qemu_virt_riscv64" / "release" / "elf"
BUILD = HERE / "build-release"
OUT = ROOT / "SIZES.md"

subprocess.run(["make", "-s", "CONFIG=release", "BUILD=build-release"], cwd=HERE, check=True, stdout=subprocess.DEVNULL)
# Only the loader itself: wrapping the release image as chain/slice.zimg would replace the debug one that
# `make test-chain` in ../loader boots and waits on for console output, which the release kernel does not print.
subprocess.run(["make", "-s", "chain/loader.elf"], cwd=ROOT / "loader", check=True, stdout=subprocess.DEVNULL)


def size(elf):
    out = subprocess.check_output([f"{CROSS}size", str(elf)], text=True).splitlines()[1].split()
    return int(out[0]), int(out[1]), int(out[2])


def lines(*files):
    return sum(len((ROOT / f).read_text().splitlines()) for f in files)


ours = [  # name, what it is, ELF, its own source files
    ("zOS loader", "checks the image, draws the screen, starts Microkit's loader", ROOT / "loader/chain/loader.elf",
     ["loader/loader.c", "loader/start.S", "loader/sha256.c", "loader/sha256.h", "splash/splash.c", "splash/draw.h"]),
    ("control", "the loop: the last word over every setpoint", BUILD / "control.elf", ["slice/src/control.c"]),
    ("broker", "grants and ends leases", BUILD / "broker.elf", ["slice/src/broker.c"]),
    ("agent", "test agent, untrusted", BUILD / "agent.elf", ["slice/src/agent.c"]),
    ("plant", "simulated joint, for the tests only", BUILD / "plant.elf", ["slice/src/plant.c"]),
    ("inspector", "shows the running system on the display; reads only", BUILD / "inspector.elf",
     ["slice/src/inspector.c"]),
]
theirs = [
    ("seL4 kernel", "MCS, release", SDK_ELF / "sel4.elf"),
    ("CapDL initialiser", "sets the system up from its description", SDK_ELF / "initialiser.elf"),
    ("monitor", "reports faults of the protection domains", SDK_ELF / "monitor.elf"),
    ("Microkit loader", "copies kernel and system into place", SDK_ELF / "loader.elf"),
]
image = (BUILD / "loader.img").read_bytes()
zeros = sorted((len(m.group()) for m in re.finditer(rb"\x00{4096,}", image)), reverse=True)
n = lambda v: f"{v:,}"

rows, total = [], [0, 0, 0, 0]
for name, what, elf, src in ours:
    t, d, b = size(elf); s = lines(*src)
    rows.append(f"| {name} | {what} | {n(s)} | {n(t)} | {n(d)} | {n(b)} |")
    for i, v in enumerate((s, t, d, b)):
        total[i] += v
glyphs = sum(int(f[1], 16) for f in (l.split() for l in subprocess.check_output(
    [f"{CROSS}nm", "-S", str(BUILD / "inspector.elf")], text=True).splitlines()) if len(f) == 4 and f[3].endswith(("_data", "_glyphs")))
safety = sum(size(e)[0] for name, _, e, _ in ours if name in ("zOS loader", "control", "broker"))
rows.append(f"| **together** | | **{n(total[0])}** | **{n(total[1])}** | **{n(total[2])}** | **{n(total[3])}** |")
rows2 = []
for name, what, elf in theirs:
    t, d, b = size(elf)
    rows2.append(f"| {name} | {what} | {n(t)} | {n(d)} | {n(b)} |")

figures = f"""## What we wrote

| Part | What it is | Source lines | Code | Data | BSS |
|---|---|---:|---:|---:|---:|
{chr(10).join(rows)}

The parts that carry the safety argument, the loader, the broker and the loop, hold {n(safety)} bytes of code; agent and plant
are the scenery of the tests, and the inspector, built for size (`-Os`), is the window onto it all; {n(glyphs)} bytes of its
code are glyph tables, and it draws with the loader's `splash/draw.h`, whose lines count with the loader. Not counted above: the headers the protection domains share (`slice/include/`,
{n(lines("slice/include/slice.h", "slice/include/log.h"))} lines), the generator of the inspector's table
(`slice/gen_system.py`, {n(lines("slice/gen_system.py"))} lines), the glyph tables (`splash/glyphs.h`, `slice/include/inspector_glyphs.h`, data, part of
the code figures) and the system description (`slice/slice.system`, {n(lines("slice/slice.system"))} lines).

## What we use, and the whole image

| Part | What it is | Code | Data | BSS |
|---|---|---:|---:|---:|
{chr(10).join(rows2)}
| **image** | `slice/build-release/loader.img`, what the zOS loader checks and starts | | | **{n(len(image))} bytes** |

Runs of at least 4 KiB of zeros in the image: {n(sum(zeros))} bytes, {100 * sum(zeros) // len(image)} % of it; the
two largest are {n(zeros[0])} and {n(zeros[1])} bytes."""

if "--check" in sys.argv:
    old = OUT.read_text() if OUT.exists() else ""
    same = figures in old
    print("SIZES.md is up to date" if same else "SIZES.md holds other figures: run python3 -I slice/sizes.py")
    sys.exit(0 if same else 1)

commit = subprocess.check_output(["git", "rev-parse", "--short", "HEAD"], cwd=ROOT, text=True).strip()
gcc = subprocess.check_output([f"{CROSS}gcc", "--version"], text=True).splitlines()[0]
OUT.write_text(f"""# Sizes

Every part of Silent Zero, in bytes. Every byte has to earn its place, so the count is kept here, next to the code, and
renewed with every change to a part: `python3 -I slice/sizes.py` builds everything and rewrites this file,
`--check` says whether it is still true.

Counted on {date.today().isoformat()} at commit `{commit}`: release configuration, RISC-V 64 (`rv64imac` for the loader,
`rv64imafdc` for the protection domains), {gcc}, seL4 Microkit 2.4.0, QEMU's `virt` machine. Code is `text`
(instructions and constants), data is initialised memory, BSS is memory that starts as zeros.

{figures}

## What the figures say

The largest single part is not the kernel but Microkit's initialiser, with almost twice the kernel's code; it runs once
at start-up, to build the system from its description. Our own parts are small beside both.

The image carries zeros. Microkit's loader copies each part of the system to its place as a whole, including its BSS,
so that memory travels as bytes: the two largest runs of zeros match the BSS of the kernel and of the initialiser to
within a few bytes. They could be cleared at start-up instead of being carried; whether that pays depends on whether
we keep Microkit's image format. The loader's README counts the loader by source file (`loader/README.md`, "Size").
""")
print(figures)
