# Linux, soon to weigh 40 million lines of code

> Linux 6.13 at 39,819,522 lines, about 25 million in drivers; most of it never loaded. report, full text.

Source · Leemhuis 2025 · LLM reviewed · updated 2026-12-05 · https://silentzero.ooo/wiki/sources/2025-leemhuis-zahlen-bitte-linux.html

Thorsten Leemhuis, "Zahlen, bitte! Linux – soon to weigh 40 million lines of code", heise online, 21 January 2025, 11 minutes. [heise](https://heise.de/-10250618). Read in full, in the English version saved by the pool on 23 October 2026. A magazine feature, not a study.

## What it shows

- **The size.** Linux 6.13, released on 20 January 2025, had 39,819,522 lines, counting code comments, blank lines, documentation and build infrastructure. At about four hundred thousand lines added every nine or ten weeks, the article expects the kernel to pass 40 million at the end of January 2025, during the development of 6.14. Growth has stayed near that pace "for several years", with single versions far off the average.
- **The parts.** Architecture code is almost 4.4 million lines; x86 is 493,010 of them. Drivers are "tens of thousands", about 25 million lines.
- **How little of it runs.** The compiler leaves out most of the tree for a given build. A Debian 12.8 desktop in a VM loaded just over a hundred of about four thousand kernel modules; on hardware about twice as many, around five per cent. Loading further modules can be forbidden after start-up with `echo 1 > /proc/sys/kernel/modules_disabled`.
- **The author's argument.** Line counts are, he writes, often a "miserable yardstick". Throwing out drivers would hurt usability, code quality and security, because drivers moved outside the tree lose review, test systems and the Kernel Self Protection Project, and stable driver interfaces would themselves add error-prone code. Shrinking generated header files, such as about five million lines of AMD graphics definitions, would bring little. His conclusion is that nothing points to harm from growth in the near future, and that Linux is "still the most successful operating system kernel in the world, despite or perhaps even because of its size".

## How

A feature in the heise series "Zahlen, bitte!", using the kernel source of 6.13 and a Debian installation. The counting method is not described beyond what the first bullet says.

## Limits

- The 39.8 million figure includes comments, blank lines, documentation and build files; the article does not give a count of executable lines.
- The "about 25 million" for drivers is stated roughly; the article does not say how drivers were counted.
- The loaded-modules figures come from one installation in a VM and one on hardware.
- The author grants that concerns about the growth are justified to a certain extent and that there are places to slim down, but argues that the size is not the problem it is made out to be; the paper uses his numbers for a different point.

## Against the wiki

- [The kernel](https://silentzero.ooo/wiki/design/kernel.html.md): **extends**. Our reading: it supplies the size of the unproven privileged code in the alternative to a small kernel; the author's own point that most of it is not loaded bears on the paper's own hedge that "an installation runs only part of that tree".
- [seL4](https://silentzero.ooo/wiki/systems/sel4.html.md): **related**. The page gives seL4's own size (10.2 thousand lines for the ARMv6 kernel in 2016); the two figures are not comparable in kind, since one counts all lines of a tree and the other a verified kernel.
- [Memory-safe code](https://silentzero.ooo/wiki/concepts/memory-safe-code.html.md): **related**, no change.

## For Silent Zero

- [The kernel](https://silentzero.ooo/wiki/design/kernel.html.md): **no change of state**. The paper's sentence in Section 2.2 ("approached 40 million lines in early 2025, about 25 million of them drivers (Leemhuis 2025)") agrees with the article. The paper says "lines", which fits the article's count; the article's count includes comments, documentation and build files, and a reader should not take the 40 million for lines of executable code.

## Related pages

- [The kernel](https://silentzero.ooo/wiki/design/kernel.html.md)
- [Memory-safe code](https://silentzero.ooo/wiki/concepts/memory-safe-code.html.md)
- [seL4](https://silentzero.ooo/wiki/systems/sel4.html.md)
