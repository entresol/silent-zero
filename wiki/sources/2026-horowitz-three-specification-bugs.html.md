# three specification bugs in seL4

> Three specification bugs in seL4, found with AI coding agents: an x86-64 interrupt bug passed through an assumed machine operation, page-table invariants that ruled out the boot state, and an invariant no state satisfied since 2014; all fixed by December 2026. report, full text.

Source · Horowitz and Dodds 2026 · LLM reviewed · updated 2026-12-20 · https://silentzero.ooo/wiki/sources/2026-horowitz-three-specification-bugs.html

Blog post by Lucy Horowitz and Mike Dodds of Oath Technologies, dated December 2026: "Three Specification Bugs in a Verified Microkernel". [oath.tech](https://oath.tech/pub/2026/12/three-specification-bugs-in-a-verified-microkernel/). Read in full. Oath Technologies describes itself in the post as a non-profit research organisation working on AI safety via formal verification. The authors examined seL4's proofs with the help of AI coding agents (Claude Code and Codex) and reported what they found to the seL4 project. Several of the l4v pull requests that fixed the reports thank Oath Technologies ([#1123](https://github.com/seL4/l4v/pull/1123), [#1125](https://github.com/seL4/l4v/pull/1125), [#1129](https://github.com/seL4/l4v/pull/1129)). This is the post the seL4 project answers in its news item of 18 December 2026, which does not name it (["The seL4 proofs are robust"](https://silentzero.ooo/wiki/sources/nd-sel4-news-proofs-robust.html.md)); the identification is ours, from the matching account and the credits in the fixes.

## What it shows

The post names three ways a formal result can fail to mean what is intended: a wrong assumption about a trusted component, a wrongly modelled starting state, and a theorem that holds vacuously because no state satisfies all its hypotheses at once, and gives one seL4 case of each.

- **A machine operation assumed correct (x86-64).** The kernel records the IOAPIC line of each interrupt in a field 5 bits wide, which holds 0 to 31. In 2024 the limit on lines was raised from 24 to 240 and the field stayed at 5 bits ([seL4 #1263](https://github.com/seL4/seL4/pull/1263), linked from the post). Later operations on the interrupt then masked or unmasked line ℓ mod 32 instead of line ℓ, so interrupts from a line numbered 32 or higher could be lost. By the authors' account no proof obligation could catch it: the proof models masking as an abstract machine function, `maskInterrupt`, and assumes that the C function of that name does what the model says. Two further details hid the mismatch. The abstract specification had recorded the line as ℓ mod 32 since a change in 2018, mirroring the C field. And an invariant allowed at most 24 lines per IOAPIC, which nothing in the proof tied to the boot check that was raised to 240. The bug occurs only in release builds; the verified configuration is always one, and a debug build stops at an assertion instead (footnote 1). The C code is fixed ([seL4 #1861](https://github.com/seL4/seL4/pull/1861), merged 26 November 2026), and so is the proof ([l4v #1139](https://github.com/seL4/l4v/pull/1139), 26 November; [l4v #1143](https://github.com/seL4/l4v/pull/1143), 30 November). The proof now has to show that the C field holds every line number the kernel accepts, a lemma fails if the proof's limit and the C code's drift apart, and the limit is read from the C source.
- **A boot state modelled wrongly (x86-64).** The abstract invariants spelled out the contents of the kernel's global page tables as they were before the SKIM window was added, so they ruled out the kernel's real state after boot. The boot code was not at fault. The fix relaxed the invariants to the property the proofs need and did not change the kernel ([l4v #1173](https://github.com/seL4/l4v/pull/1173), merged 9 December 2026). Until December 2026 the proofs also started from one hand-built kernel state; they may now start from any state that satisfies the invariants and corresponds to an abstract initial state ([l4v #1172](https://github.com/seL4/l4v/pull/1172)).
- **A vacuous invariant.** The refinement proofs on both sides of the middle, design-level layer assume an invariant called `invs'`, a conjunction that had 24 parts. Three of them contradicted each other. One requires every global reference of the kernel, the idle thread among them, to lie in a memory region reserved for the kernel's data. Another requires the idle thread to be a heap object. The third, `pspace_domain_valid`, forbids any heap object in the reserved region. So no state satisfied `invs'`, and every theorem that assumed it, the refinement proofs connecting the abstract specification to the C code included, was vacuously true. All three parts were in l4v's first public release of 2014, so this held for at least twelve years. The authors explain why it stayed hidden. The inductive step of such a proof still goes through when no state satisfies its premise, and only the base case would have exposed the contradiction; because boot is not verified, the base case is an axiom. A sanity check that an example state satisfies `invs'` existed for ARM, AArch64 and RISC-V, the architectures with information-flow proofs, but it assumed two of the three parts for that state as axioms, and those axioms contradicted each other. The fix deleted `pspace_domain_valid` with the lemmas that maintained it, since no proof made use of it, and otherwise added or rewrote 17 lines, all to remove references to it ([l4v #1123](https://github.com/seL4/l4v/pull/1123), merged 23 November 2026). The authors infer that no proof relied on the contradiction, because deleting it would otherwise have broken that proof.

On what followed, the post says the seL4 project, over the next two weeks, replaced assumptions about the example states with proofs ([l4v #1127](https://github.com/seL4/l4v/pull/1127)) and corrected other initialisation assumptions ([#1125](https://github.com/seL4/l4v/pull/1125), [#1129](https://github.com/seL4/l4v/pull/1129)). It also proved that a concrete design-level state satisfies the new `invs'` and corresponds to the abstract initial state ([l4v #1156](https://github.com/seL4/l4v/pull/1156)). A witness from the C code up to the abstract specification has since been merged ([l4v #1182](https://github.com/seL4/l4v/pull/1182)), "though some machine-level assumptions are still left open".

The authors judge the bugs largely harmless for seL4 as it is today, because trust in seL4 also rests on years of proof design, kernel engineering and human judgement. They warn that such problems may become more serious, even a security risk, if systems like seL4 are built with AI agents: when hypotheses contradict each other, automation closes any goal, and the proof script looks like one that did real work. Their conclusion is that trustworthy specification will be difficult, and that the issues in seL4 support that view.

## How

The authors read the l4v proofs and the seL4 sources with AI coding agents, reported the issues to the seL4 project and wrote the post afterwards, with links to the lines, commits and pull requests concerned. There are no measurements; each finding can be followed through its links. The post says that AI assisted in writing it and in the work it describes, and that the seL4 team read it before publication and corrected several misunderstandings.

## Limits

The authors say that a coding agent, unlike a proof, gives no guarantee that it found every specification issue, and that the interpretation and any remaining technical errors are their own. They describe three issues and do not count all they reported.

A careful reader adds:

- Two of the three cases concern x86-64 alone. The vacuous invariant is in the generic part of the proofs; the post does not list the architectures the fix touched.
- The post does not say whether the proofs of the MCS configuration had the same invariant. What the wiki found on the MCS branch is in [making the seL4 proofs LLM-safe](https://silentzero.ooo/wiki/sources/2026-klein-llm-safe-sel4.html.md).
- That no proof used the contradiction is the authors' inference from the size of the fix. The seL4 side argues the same way ([making the seL4 proofs LLM-safe](https://silentzero.ooo/wiki/sources/2026-klein-llm-safe-sel4.html.md)).
- The post does not say how often seL4 runs on x86-64 hardware with more than 32 IOAPIC lines.

## Against the wiki

- ["The seL4 proofs are robust"](https://silentzero.ooo/wiki/sources/nd-sel4-news-proofs-robust.html.md): **identifies** the blog post the item answers. The item's account, one vacuous theorem statement and other issues covered by stated assumptions about machine operations and boot, fits the post's three cases. Our reading: the item does not say that one of those cases was a bug in the kernel's C code, fixed in November 2026.
- [Functional correctness](https://silentzero.ooo/wiki/concepts/functional-correctness.html.md): **extends**. Each limit the page lists has a case in seL4 itself: an assumption about a machine operation that did not hold, and a theorem statement that held vacuously.
- [seL4](https://silentzero.ooo/wiki/systems/sel4.html.md): **extends**. The proof claims stand; the page now dates the vacuity and its fix.
- [an empirical study of bugs in formally verified distributed systems](https://silentzero.ooo/wiki/sources/2017-fonseca-empirical-study-correctness.html.md): **confirms in kind**, our reading: the problems lay in a specification and at the seam to unverified code, here in a verified kernel rather than in distributed systems.
- [Proof automation](https://silentzero.ooo/wiki/concepts/proof-automation.html.md): **extends**. The authors argue that cheap proofs by AI make specification errors more dangerous, and suggest witness proofs as one task an AI could take on.

## For Silent Zero

- [The kernel](https://silentzero.ooo/wiki/design/kernel.html.md): **bears on, no change of state**. Our reading: seL4's functional correctness stays proven, and the post shows where a real bug passed the proof, at an assumed machine operation and at the unverified boot. Neither platform-specific case is on RISC-V, the paper's platform. Whether the paper's sentences on what the proof shows should say more about its assumptions is a question for the team, raised in the pull request of 20 December 2026.

## Sources

- ["The seL4 proofs are robust"](https://silentzero.ooo/wiki/sources/nd-sel4-news-proofs-robust.html.md)
- [making the seL4 proofs LLM-safe](https://silentzero.ooo/wiki/sources/2026-klein-llm-safe-sel4.html.md)

## Related pages

- [The kernel](https://silentzero.ooo/wiki/design/kernel.html.md)
- [Functional correctness](https://silentzero.ooo/wiki/concepts/functional-correctness.html.md)
- [Proof automation](https://silentzero.ooo/wiki/concepts/proof-automation.html.md)
- [Rattle](https://silentzero.ooo/wiki/systems/rattle.html.md)
- [seL4](https://silentzero.ooo/wiki/systems/sel4.html.md)
- [an empirical study of bugs in formally verified distributed systems](https://silentzero.ooo/wiki/sources/2017-fonseca-empirical-study-correctness.html.md)
- [MachCSL, the xv6 kernel proved on RISC-V with AI agents](https://silentzero.ooo/wiki/sources/2026-kaashoek-extending-concurrent-separation.html.md)
