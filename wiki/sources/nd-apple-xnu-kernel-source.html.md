# Apple: the XNU kernel source, README

> XNU README: Apple’s hybrid of Mach and FreeBSD components with the IOKit driver API. report, full text.

Source · LLM reviewed · updated 2026-12-05 · https://silentzero.ooo/wiki/sources/nd-apple-xnu-kernel-source.html

Apple, README of the `xnu` repository in `apple-oss-distributions` on GitHub, undated, saved by the research pool on 23 October 2026. [GitHub](https://github.com/apple-oss-distributions/xnu). The paper cites it as "Apple n.d.", accessed 19 October 2026. Read in full: the README text as saved; the repository's other files were not read.

## What it shows

- **What XNU is.** The kernel is part of the Darwin operating system for macOS and iOS. The name stands for "X is Not Unix". It is "a hybrid kernel combining the Mach kernel developed at Carnegie Mellon University with components from FreeBSD and a C++ API for writing drivers called IOKit". It runs on x86_64 and ARM64, single and multi-processor.
- **Its layout.** The source tree names `osfmk` ("Mach kernel based subsystems"), `bsd` ("BSD subsystems code"), `libkern` (the C++ IOKit library for drivers and kernel extensions), `pexpert` (platform-specific code), `security` (mandatory access check policy interfaces) and `libsyscall`.
- **The rest of the page.** Build, debug and install instructions: build variants such as `DEVELOPMENT` and `RELEASE`, kernel caches, boot arguments with a fall-back to the previous kernel cache, and where installed headers go. It lists DriverKit headers for user-space drivers (`/System/DriverKit/usr/include`) next to kernel-extension headers.

## How

A repository front page; the README describes the source as Apple publishes it and gives no history, size, licence discussion or measurement.

## Limits

- It is Apple's own description of its own project. It gives no date, no version and no count of lines.
- It says what XNU combines, not how much of Mach remains in it, and it says nothing about other kernels descended from Mach.
- Our reading: the paper's sentence "Mach survives mainly inside Apple's hybrid XNU kernel" cites this page for the hybrid design and the Mach origin. The word "mainly" is the paper's own judgment and is not in the README; the README supports "inside a hybrid kernel".

## Against the wiki

- [Improving IPC by Kernel Design](https://silentzero.ooo/wiki/sources/1993-liedtke-improving-ipc-kernel.html.md), [L4 Microkernels, the Lessons from 20 Years](https://silentzero.ooo/wiki/sources/2016-heiser-l4-microkernels-lessons.html.md): **extends** as history. Those pages give the Mach comparison that Liedtke's L3 and the L4 line answered; this README gives the paper's pointer for where Mach continues.
- [seL4](https://silentzero.ooo/wiki/systems/sel4.html.md): **no change**. The family history there stays as it is.

## For Silent Zero

No `design/` page changes. The source backs one half-sentence of the paper's Section 2.1, a historical aside; it bears on no claim about the design.

## Related pages

- [The kernel](https://silentzero.ooo/wiki/design/kernel.html.md)
- [seL4](https://silentzero.ooo/wiki/systems/sel4.html.md)
- [Improving IPC by Kernel Design](https://silentzero.ooo/wiki/sources/1993-liedtke-improving-ipc-kernel.html.md)
- [L4 Microkernels, the Lessons from 20 Years](https://silentzero.ooo/wiki/sources/2016-heiser-l4-microkernels-lessons.html.md)
