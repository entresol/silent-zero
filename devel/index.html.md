# Develop with Silent Zero

> For people who build, verify or just want to look inside. Everything here is open; the label says what works today.

## Get involved

We are looking for people who know firmware, formal verification or robots, and who want to test this argument before the architecture hardens around it.

- Discuss an idea or ask a question: [Discussions](https://github.com/entresol/silent-zero/discussions).
- See what the sources behind the paper show, page by page: the [wiki](https://silentzero.ooo/wiki/).
- Point out a flaw, a wrong claim or a missing source: [Issues](https://github.com/entresol/silent-zero/issues).
- Propose a change to the paper or the code: a pull request; [CONTRIBUTING.md](https://github.com/entresol/silent-zero/blob/main/CONTRIBUTING.md) says how we work.

## Start here

- **Architecture on one page** (available now): What the parts are and why nothing at the base is new. [The paper](https://silentzero.ooo/silent-zero.pdf)
- **What is proven, what is assumed** (available now): The kernel page lists the proof status per configuration: proven, not stated, tested, assumed. [Kernel](https://silentzero.ooo/wiki/design/kernel.html)
- **Read the code** (available now): The loader (under 8 KB on RISC-V), the first slice on seL4 Microkit with its inspector, the boot screen and the build scripts. SIZES.md counts every part in bytes. [Code](https://github.com/entresol/silent-zero)
- **Run the loader in QEMU** (available now): Needs clang with the RISC-V target, ld.lld and QEMU; `make test` boots a good image and tampered ones. The steps are in the README; not yet checked on a clean machine. [README](https://github.com/entresol/silent-zero/blob/main/loader/README.md)
- **Where we are unsure and want help** (available now): Every wiki page ends with its open questions; the Issues collect what the team has to decide. [Wiki](https://silentzero.ooo/wiki/)
- **How AI helps with proofs** (available now): A model proposes, the proof checker judges. The wiki collects what is known. [Proof automation](https://silentzero.ooo/wiki/concepts/proof-automation.html)
- **Who else is building this** (available now): The wiki sets the agent operating systems and sandboxes that exist today side by side, with what each shows and what it leaves open. The verified research kernels and the certified robot stacks have pages too. [Agent operating systems](https://silentzero.ooo/wiki/concepts/agent-operating-systems.html)
- **The broker: how authority is handed out** (in progress): A first broker runs in the slice: it grants, narrows and revokes leases, and the loop enforces them. Tested in QEMU, nothing proven; the design goes further. [Design](https://silentzero.ooo/wiki/design/broker.html)
- **Add a component on top of the kernel** (planned): A static system description with protection domains and channels. [Static system](https://silentzero.ooo/wiki/design/static-system.html)
- **Build the image yourself** (planned): A reproducible build from source.
- **Contribute** (available now): CONTRIBUTING.md says how we work: branches, pull requests, the changelog. [CONTRIBUTING.md](https://github.com/entresol/silent-zero/blob/main/CONTRIBUTING.md)
- **Follow along** (available now): The changelog says what changed in substance, the wiki log what was worked in each day. [Changelog](https://github.com/entresol/silent-zero/blob/main/CHANGELOG.md)

## See it run

Recordings made from this repository, in QEMU and not edited: the serial console, and beside it the screen where there is one. Each says on which machine it runs. Newest first.

- [A window onto the running system](https://silentzero.ooo/assets/video/slice-inspector.mp4) (2026-12-25, 43 s): The zOS loader checks the image and starts the slice; the inspector, a protection domain that only reads, takes over the display and shows what the system description declares and what the loop does. Then it writes where it may only read: the kernel stops it, and the loop never notices. The video ends on the stopped window beside the tests' result for that case. QEMU virt, seL4 Microkit 2.4.0 with MCS; not seL4's verified configuration.
- [The loader starts the first slice](https://silentzero.ooo/assets/video/loader-slice-boot.mp4) (2026-12-25, 21 s): OpenSBI, the zOS loader with its hash check, Microkit's loader, seL4 with MCS and the slice's protection domains, until the control loop runs; then the same image with one bit flipped, stopped by the loader. QEMU virt; not seL4's verified configuration.
- [The loader starts the official seL4 kernel](https://silentzero.ooo/assets/video/loader-sel4-boot.mp4) (2026-10-31, 24 s): On QEMU's model of the HiFive Unleashed, the board seL4's MCS proof is for: the image checks out and seL4 runs to user space; then the same image tampered with, stopped before the kernel starts.
- [seL4 boots on RISC-V](https://silentzero.ooo/assets/video/sel4-riscv-boot.mp4) (2026-10-30, 41 s): Where it started: an unmodified seL4 release kernel boots to user space in QEMU, seen on its serial console.

Looking for the other door? [Users](https://silentzero.ooo/use/index.html.md)
