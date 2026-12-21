# an empirical study of bugs in formally verified distributed systems

> 16 bugs in three verified distributed systems, 11 in the shim between verified and unverified code, two in specifications; known through a blog summary. report, partial.

Source · Fonseca et al. 2017 · LLM reviewed · updated 2026-12-04 · https://silentzero.ooo/wiki/sources/2017-fonseca-empirical-study-correctness.html

Fonseca and co-authors. "An Empirical Study on the Correctness of Formally Verified Distributed Systems", EuroSys 2017 (venue as the summary gives it). The pool links to [a blog summary](https://blog.acolyer.org/2017/05/29/an-empirical-study-on-the-correctness-of-formally-verified-distributed-systems/) by Adrian Colyer in "the morning paper", 29 May 2017. **This page rests on that secondary summary and not on the paper itself.** Every figure below is the summary's report of the paper; none was checked against the paper. The summary quotes the paper in places; the quoted phrases below are those quotations, taken second hand. The summary's comments section is a third layer and is marked where used.

## What it shows

- **Bugs in verified systems.** The authors examined three verified distributed systems, IronFleet, Chapar and Verdi, by code review and testing. They found 16 bugs, "many of which produce serious consequences", including crashing servers, wrong results for clients and invalidated verification guarantees (summary, opening section).
- **No protocol bugs.** None of the three verified systems had a protocol-level bug. All of the unverified systems the authors sampled did. For those, the authors sampled bugs from issue trackers over one year; the systems are mature, widely used and built by large teams, not research prototypes (summary).
- **Three kinds of bug.** By far the largest group lay in the shim layer, the interface between verified and unverified code, where developers' assumptions about the environment did not hold. Two of the 16 were in the specifications. Some were in the verification tools: a verifier could falsely report that a program passed. All the verifier bugs were in functions outside the verifier's core components (summary).
- **The count in the shim layer.** The summary gives 11 shim-layer bugs; 5 of the 11 concerned communication. The authors conclude that strong guarantees on communication logic would prevent half the shim bugs and call for composable verified RPC libraries (summary, quoting the paper). Our arithmetic: 16 less 11 shim bugs less 2 specification bugs leaves 3 for the verifiers, a figure the summary does not state.
- **Examples of wrong assumptions** (summary): the Verdi server assumed that one `recv` call returns a whole request and failed on a partial one; Chapar used UDP but did not handle dropped packets, assuming a reliable network; Verdi separated commands and arguments by newlines and spaces without escaping them; developers assumed that disk operations are atomic across a crash; buffers were too small for all inputs; input size limits of library calls were not respected. The summary adds that a few bugs, such as pitfalls inside the libraries used, would always be hard to find.
- **A test toolchain.** The authors built a toolchain called PK that caught 13 of the 16 bugs. Its parts, as the summary lists them: integrity checks for messages and abstract state machines, timeouts to test liveness, a file-system and network fuzzer, negative testing (introduce a bug on purpose and confirm that the specification detects it), proving more properties of the specification, and test cases for the verifier itself. They write that routine testing of verifiers and fail-safe designs "should become [established] practices".
- **Their conclusion.** Verification is beneficial but "posits assumptions that must be tested" (summary, quoting the paper). The summary's author adds that the answer is not to give up verification.

## How

An empirical study: code review and testing of three verified systems, a one-year sample of bugs from the issue trackers of unverified systems, and a classification of what was found. Which systems were sampled, how many bugs, and how the bugs were chosen are not in the summary.

## Limits

- **A summary, not the paper.** Method, counts per system, the list of unverified systems and the bug taxonomy beyond the three groups are not in the text this page rests on. The page stays `drafted` for that reason.
- **The comparison is uneven**, as the summary itself says. The unverified systems have been used in many environments by many users; the verified ones have not been tested that way. So "no protocol bugs in verified systems" is not a like-for-like result.
- **Reader's objections in the comments** (third party, unchecked): one reader notes that protocol bugs can be costlier to fix than implementation bugs, because they may be design flaws; the summary's author agrees. Another says Zookeeper's protocol ZAB had a hand proof, so the comparison with a system lacking a proven protocol supports proofs; he gives no reference for a later automated proof, and we did not check it.
- **Age and scope.** The systems are distributed protocols from 2017, not kernels. Our reading: the transfer to a microkernel is by analogy, through the seam between proof and environment, not through the same code.

## Against the wiki

- [Functional correctness](https://silentzero.ooo/wiki/concepts/functional-correctness.html.md): **extends**. The page lists what a proof assumes (compiler, hardware, boot code) and notes that it says nothing about whether the specification is right. This source adds, for distributed systems, two specification bugs and bugs in verifiers, and puts most of the bugs in the layer between proved and unproved code.
- [The static system](https://silentzero.ooo/wiki/design/static-system.html.md): **bears on**. The generated capabilities of Microkit are not proved to match the description; the seam there is the kind this source found bugs in. See the row on generated capabilities.
- [Drivers](https://silentzero.ooo/wiki/design/drivers.html.md): **bears on**; our reading: the driver island and the IOMMU configuration are the seams of Silent Zero where the same kind of unstated assumption could sit.
- [seL4](https://silentzero.ooo/wiki/systems/sel4.html.md) and [The kernel](https://silentzero.ooo/wiki/design/kernel.html.md): no change. Nothing in the source concerns seL4.

## For Silent Zero

The paper's Section 6 cites this source for the sentence that, in three verified distributed systems, 11 of 16 bugs lay in the layer between verified and unverified code and two in the specifications. The summary supports both counts (11 shim bugs and 2 specification bugs among 16), with the limits above. It does not bear on any design page's proven, tested or assumed state; it supports the paper's rule that the seams on the two critical paths be few and specified. The comparison with unverified systems is not used by the paper.

## Related pages

- [Drivers](https://silentzero.ooo/wiki/design/drivers.html.md)
- [The kernel](https://silentzero.ooo/wiki/design/kernel.html.md)
- [The static system](https://silentzero.ooo/wiki/design/static-system.html.md)
- [Functional correctness](https://silentzero.ooo/wiki/concepts/functional-correctness.html.md)
- [seL4](https://silentzero.ooo/wiki/systems/sel4.html.md)
- [three specification bugs in seL4](https://silentzero.ooo/wiki/sources/2026-horowitz-three-specification-bugs.html.md)
