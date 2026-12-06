# CoreFi

> CoreFi: a CSP-derived calculus for Microkit components over bounded buffers that drop when full; deadlock freedom and determinism proved for acyclic systems, in Lean 4. proof, read in part.

Source · Liu and Potanin 2026 · LLM reviewed · updated 2026-12-06 · https://silentzero.ooo/wiki/sources/2026-liu-corefi-core-calculus.html

Yan Liu and Alex Potanin, "CoreFi: A Core Calculus for Embedded Systems with Bounded Shared-Memory Channels", arXiv 2611.40661v1 [cs.PL], 30 November 2026. 24 pages, preprint, no venue named. [arXiv](https://arxiv.org/abs/2611.40661). Read in part: the abstract, the introduction, §2, the prose of §3.1, §4, §5.1 and the start of §6, the related work and the conclusion; the formal definitions and the proofs of §3, §5 and §6 were not followed line by line.

## What it shows

- **The claim (abstract, §1).** A component's program becomes an orchestration of its sends, receives and named computation steps, derived from CSP, so that the communication protocol is a program of its own and can serve as the model of the system. The authors prove that every system keeps its buffers within capacity (§1, §5, given the initial configuration the boot leaves, §4.2) and that every well-formed system is deadlock-free, in an open-system form that tolerates waiting on the environment, and deterministic (abstract, §1).
- **The channel semantics (§1, §3.1).** An asynchronous channel is a bounded buffer in shared memory; a send to a full buffer drops its value, a receive on an empty buffer blocks. A synchronous channel is a rendezvous. The authors say this follows embedded practice and differs from the blocking queues of standard process calculi.
- **The platform as one rule (§1, §4).** The composition of components has no parallel operator. It reads each component's current invocation from the platform's scheduling rule, starting from the configuration the boot leaves. The authors instantiate it on [seL4](https://silentzero.ooo/wiki/systems/sel4.html.md) and [Microkit](https://silentzero.ooo/wiki/systems/microkit.html.md): protection domains, channels and memory regions are the components, channels and regions of the calculus (§4.2).
- **Well-formed (abstract, §5.1).** A system is well-formed when its communication dependencies are acyclic and its guarded choices partition the state space. For Microkit, synchronous calls must go to a higher priority, which excludes cycles of calls (§4.2).
- **Abstraction (abstract, §6).** Computation steps change only a component's local state, so they can be merged into larger steps; a refinement relation carries trace properties from the smaller model to the full one. Determinism is not a trace property and is proved of the system itself.
- **Mechanisation (§1, §8).** The semantics and the theorems are written in Lean 4 with CSLib, "assisted by a coding agent"; the development is on GitHub ([github.com/fiducia-lang/fidus](https://github.com/fiducia-lang/fidus)).
- **Running example (§2).** A network data diode, forwarding packets one way between two Ethernet drivers and dropping when the downstream ring is full, written once in C after Microkit's Ethernet example and once in CoreFi.

## How

A calculus with no silent steps, a platform rule for Microkit and Lean proofs. Microkit's own guarantees are taken as given: mappings and rights are fixed at boot and enforced by the platform, and the calculus "never checks them" (§4.2). The boot is not modelled beyond the initial configuration, which is taken as given (§4.2).

## Limits

The authors name three open steps (§8): a compiler from the language to an executable image for Microkit with case studies, a proof that what runs corresponds to what the theorems speak about, and verification of properties beyond the structural ones, with the open question whether the abstracted model scales to the state spaces of practical systems. The MCS scheduler's budgets are named as a future extension of the platform rule that would bring timing and fairness in (§8).

A careful reader adds the following (inference). The theorems speak about the calculus and the platform rule, not about the code or about a running Microkit system. The preprint has no peer review stated. The coding agent's role in the proofs is mentioned in one clause; whether Lean's checking covers it fully is not stated in the parts read.

## Against the wiki

- [Microkit](https://silentzero.ooo/wiki/systems/microkit.html.md): **extends**. A formal model of Microkit's channels, regions and run-to-completion scheduling, by third parties.
- [seL4](https://silentzero.ooo/wiki/systems/sel4.html.md): **related**. It builds on the verified kernel as a platform and does not extend the proofs of the kernel itself.
- [Proof automation](https://silentzero.ooo/wiki/concepts/proof-automation.html.md): **related**. The Lean development was written with a coding agent, as the abstract says; the page's other entries concern proofs for existing systems.

## For Silent Zero

- [The static system](https://silentzero.ooo/wiki/design/static-system.html.md): **bears on, no change of state**. A fixed set of components and channels is what the model needs; its deadlock-freedom result is a candidate tool for the static description, not yet a part of it. Our reading.
- [Real-time loops](https://silentzero.ooo/wiki/design/real-time-loops.html.md), [The safety path](https://silentzero.ooo/wiki/design/safety-path.html.md): **no bearing**. No timing is modelled yet.

## Related pages

- [Real-time loops](https://silentzero.ooo/wiki/design/real-time-loops.html.md)
- [The safety path](https://silentzero.ooo/wiki/design/safety-path.html.md)
- [The static system](https://silentzero.ooo/wiki/design/static-system.html.md)
- [Proof automation](https://silentzero.ooo/wiki/concepts/proof-automation.html.md)
- [Microkit](https://silentzero.ooo/wiki/systems/microkit.html.md)
- [seL4](https://silentzero.ooo/wiki/systems/sel4.html.md)
