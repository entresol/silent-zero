---
type: source
id: 2026-anthropic-llms-formal-verification
status: reviewed
read: partial
kind: progress
sources: [2026-anthropic-llms-formal-verification]
updated: 2026-12-20
---

# Lucas et al. 2026: LLMs are making formal software verification feasible at a much larger scale

Keane Lucas, Aengus Lynch, Nicholas Carlini, Jason Gross and twelve others, Anthropic's Frontier Red Team, in collaboration with Theorem; published 22 October 2026. [Post](https://www.anthropic.com/research/formal-verification). Read from the post as saved on 20 December 2026; the appendix it links and the published proofs were not read, so `read: partial`.

## What it shows

- **No-crash proofs on binaries.** Claude proved, for 239 entry points across 123 libraries of Google's OSS-Fuzz, that the compiled program never crashes on any input up to 64 MB, sometimes after patching bugs it found. The specification is generated from the library's existing fuzz test: the test never crashes, with AddressSanitizer's checks counting as crashes. The proofs are about compiled RISC-V instructions and total about 180 million lines of Rocq, a typical one about 600,000 lines for a binary with a median of 18,000 instructions ("Turning tests into proofs"). The post calls this, "to our knowledge", the first large-scale effort to apply AI-driven formal verification to production software at the assembly level.
- **What is trusted.** The formal models of RISC-V and of Linux processes, the exact theorem statements, and the Rocq checker; footnote 5 adds the hardware, OS and OCaml compiler under Rocq. The proofs assume "a single-threaded static binary with a fixed memory budget on a RISC-V CPU using Linux OS".
- **Bugs found on the way.** Attempts at the proofs found hundreds of bugs, among them an out-of-bounds write reachable only by inputs of about 20 MB with one layout, and a rediscovery of a libexpat CVE ("Finding and fixing bugs").
- **Other case studies.** Claude wrote a formal specification of RFC 1950 and proved that the Linux kernel's zlib implements it, on the x86 binary, "using Claude-generated (and heavily tested) formal semantics of the x86 ISA"; footnote 7 says single-stepping these semantics boots an Ubuntu userspace and that generating them found "hundreds of mistakes in the official reference documentation". A Claude-written interpreter for a large subset of Python, in Rust, was proved in [[verus]] to follow CPython's semantics as an academic paper states them; on over 1.7 million random programs it matched CPython in 99.95 per cent of tests.
- **Cost.** Proofs "can take hundreds of millions of tokens". On 36 small tasks, Opus 5.5 proves half with about 40 per cent fewer tokens than Opus 5; agents sharing a workspace needed 17 per cent fewer tokens than agents alone.
- **seL4 as the benchmark of old cost.** The post says seL4 took two person-years to implement and 20 to verify, without a citation.
- **Expectation.** Formal verification "will soon be as practical as fuzzing is today for almost all production software" (conclusion). That is the authors' forecast, not a result.

## How

Claude agents wrote proofs over Theorem's RISC-V instruction semantics and Linux process semantics; Rocq's kernel checked them. Agents could patch the code they were proving, which the post says opens the door to reward hacking; patches were penalised and audited (footnote 6). Over a few weeks.

## Limits

The post names its own limits. "'Formally verified' does not mean 'bug-free'"; the model of the machine may differ from reality; the proofs cover single-threaded static RISC-V binaries linked against musl, while most users run x86 or Arm with glibc; AddressSanitizer does not catch every memory-safety bug; not every entry point was proved, and entry points do not cover a whole library.

A careful reader adds: the no-crash statement is only as strong as the fuzz test it comes from. The x86 semantics are tested, not proved, and the post says "we can not be sure our semantics themselves are perfect". The figures are the vendor's own, and Anthropic makes the Claude models that write this wiki.

## Against the wiki

- [[proof-automation]]: extends it with the largest volume of machine-written proof in the wiki, about compiled binaries rather than kernel source.
- [[sel4]]: the post's cost figure (2 person-years to build, 20 to verify) is close to the wiki's 20 person-years for the first proof ([[2009-klein-sel4-formal-verification]]); it does not cite a source.
- [[rattle]] and [[rattle-x86-model]]: our reading, the public precursor of the x86 model and of the verified zlib. The post does not name Rattle, and Rattle's documents read here do not cite the post.
- [[ai-vulnerability-discovery]]: extends it. Proof attempts found bugs that fuzzing missed, by the authors' account.

## For zOS

Our reading: support for the paper's Section 2.3, that proving correctness is getting cheaper, at the level of user programs on Linux. It proves no kernel, driver or real-time property, and no `design/` page changes state.
