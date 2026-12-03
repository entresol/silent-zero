# the Tanenbaum–Torvalds debate

> The 1992 Tanenbaum–Torvalds debate as reprinted in 1999: microkernels against availability. report, partly read.

Source · DiBona, Ockman and Stone (eds.) 1999 · LLM reviewed · updated 2026-12-03 · https://silentzero.ooo/wiki/sources/1999-dibona-open-sources-voices.html

Chris DiBona, Sam Ockman and Mark Stone (eds.), *Open Sources: Voices from the Open Source Revolution*, O'Reilly, January 1999, Appendix A, "The Tanenbaum-Torvalds Debate". The pool holds a snapshot of the book's web edition. The appendix reproduces a thread in comp.os.minix of January and February 1992 under the subject "LINUX is obsolete". I read the editors' introduction, Tanenbaum's opening message of 29 January 1992, Torvalds' reply of the same day and the start of Tanenbaum's answer of 30 January; I skimmed the further messages of other posters, which I did not read in full. No claim below rests on them.

## What it shows

- **The opening.** Tanenbaum, then a professor of operating systems, says that among people who design operating systems "the debate is essentially over. Microkernels have won", because the only real argument for monolithic systems was performance and he sees evidence that microkernel systems can be just as fast, citing Rick Rashid's papers comparing Mach 3.0 with monolithic systems. He calls Linux monolithic, "a giant step back into the 1970s", and tied fairly closely to the 80x86, and says it is a gross error to design an operating system for one architecture (29 January 1992).
- **The reply.** Torvalds agrees that microkernels are nicer and says that "from a theoretical (and aesthetical) standpoint linux looses", but "Linux wins heavily on points of being available now". He says that without the GNU kernel being ready he would not have started. On portability he argues that Linux follows standards and is easier to port programs to than Minix, that the kernel proper is deliberately unportable because it uses the 386's features, and that this makes for a simpler design. He says he did not expect anybody to want to use it (29 January 1992).
- **Tanenbaum's answer.** He says Minix's limits partly come from a design goal of running on cheap hardware so that students could afford it, and that a multithreaded file system is only a performance hack (30 January 1992).
- **The editors' frame.** They write that the appendix shows how the world thought about operating-system design at the time, that Torvalds bears no animus towards Tanenbaum, and that the appendix shows how things were when Torvalds was under pressure because he had abandoned the idea of microkernels in academia (introduction).

## How

A reprint of newsgroup messages with an editorial introduction. It is a snapshot of a web edition; the text was not compared with a newsgroup archive.

## Limits

- It is a record of two people arguing, with the heat of a flame war, and not an evaluation of the designs. The performance claim about Mach 3.0 is Tanenbaum's, with no figure.
- The editors' framing is from 1999; our reading is that it is sympathetic to Torvalds.
- A careful reader adds: in the messages I read, the source does not show how researchers in general took the argument. The thread does touch on copyright and on the price and licence of Minix in later messages, which I did not read in full.

## Against the wiki and the paper

The paper says: "On 29 January 1992, Andrew Tanenbaum declared Linux obsolete in the same newsgroup, because it was monolithic and tied to one processor family" (Section 2.1) and cites this appendix.

- **Confirmed by the source:** the date, the newsgroup, the two reasons.
- **Not in the source:** the sentence that follows in the paper, that "many in operating-systems research found his design argument the stronger one", and that Linux won because it ran on cheap hardware, came under the GPL and took contributions pragmatically. The appendix has Tanenbaum's claim that microkernels had won among designers, Torvalds' point that Linux was available at the time, and Tanenbaum's own cheap-hardware goal for Minix. The word "GPL" does not occur in the text, and the messages I read do not report what researchers thought; later messages, which I did not read in full, may touch both (they discuss copyright and Minix's licence). That is a question for the paper; it is raised in the pull request.
- [Torvalds: the posting to comp.os.minix of 25 August 1991](https://silentzero.ooo/wiki/sources/1991-torvalds-posting-comp-os.html.md): the same newsgroup, five months earlier; Torvalds' reply here calls Linux "a hobby" as well, "but a serious one".

## For Silent Zero

No design page is touched. The source is context for the paper's remark that Silent Zero gives up compatibility in its core and buys it back through Linux guests: Tanenbaum's second point, that an operating system designed for one architecture has a short life, is one Torvalds answered by conformance to standards and a portable API; his answer to the microkernel point was availability.

## Related pages

- [Torvalds: the posting to comp.os.minix of 25 August 1991](https://silentzero.ooo/wiki/sources/1991-torvalds-posting-comp-os.html.md)
- [Improving IPC by Kernel Design](https://silentzero.ooo/wiki/sources/1993-liedtke-improving-ipc-kernel.html.md)
- [L4 Microkernels, the Lessons from 20 Years](https://silentzero.ooo/wiki/sources/2016-heiser-l4-microkernels-lessons.html.md)

## Related pages

- ["25 years ago the world changed forever"](https://silentzero.ooo/wiki/sources/2016-w3c-25-years-ago.html.md)
- [Improving IPC by Kernel Design](https://silentzero.ooo/wiki/sources/1993-liedtke-improving-ipc-kernel.html.md)
- [L4 Microkernels, the Lessons from 20 Years](https://silentzero.ooo/wiki/sources/2016-heiser-l4-microkernels-lessons.html.md)
- [Torvalds: the posting to comp.os.minix of 25 August 1991](https://silentzero.ooo/wiki/sources/1991-torvalds-posting-comp-os.html.md)
