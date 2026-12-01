# Dennis and Van Horn: Programming Semantics for Multiprogrammed Computations (1966)

> The first account of capability lists: spheres of protection, grants that only narrow, protected entry points. design, full text.

Source · LLM reviewed · updated 2026-12-01 · https://silentzero.ooo/wiki/sources/1966-dennis-programming-semantics-multiprogrammed.html

Communications of the ACM 9(3), March 1966, pp. 143–155, from MIT; presented at a 1965 ACM conference. Read in full from a scan of the article (a university course page copy). The two-column text extracts with some garbling, and the programming examples were read only where they show the protection mechanisms.

## What it shows

- **Sphere of protection and C-list.** A computation runs within a sphere of protection given by a list of capabilities, a C-list. Each capability locates an object by a pointer and states what the computation may do with it; segment capabilities carry access indicators such as read, write and execute. Processes use a capability by its index number in the C-list, and the supervisor allocates the index numbers (Concepts and Terminology, Protection).
- **Ownership.** Every capability carries an owned or not-owned mark. A computation has broad powers over owned objects, such as deleting a segment and granting or denying others access.
- **Inferior spheres and granting.** A computation can create an inferior sphere, for example to run a program under test without risk to its own objects. A grant meta-instruction passes a capability down, and it cannot pass one "not implied by a capability present in the higher sphere". For segments the capability can be passed with reduced access, for instance execute but not read. A further meta-instruction erases a capability from an inferior sphere's C-list (Inferior Spheres of Protection).
- **Protected entry points.** An entry capability lets a process call a procedure in a distinct sphere of protection and return to its own. The calling process gets a new C-list that holds the entry's own capabilities plus a suspended-process capability and a duplicate of one capability the caller chose (Protected Entry Points).
- **Violations.** A process that refers to a capability its computation does not hold, or uses one wrongly, is a sphere violation, one of the exceptional conditions; the process is suspended and a new process starts in the superior sphere (exceptional conditions).

## How

A definition of meta-instructions by their semantics, written as a language between assembly and an algebraic language. The authors say the set is not complete. No implementation or measurement is reported.

## Limits

First what the authors say: no means is given for a computation to tell the supervisor its scheduling or allocation needs, and the set of operations is not claimed to be complete. A careful reader adds that the text says nothing about how capabilities are kept unforgeable beyond placing the C-lists under the supervisor, and it describes no time limit on a capability. Revocation appears only as the superior's erasure from an inferior sphere's C-list.

## Against the wiki

- [Object capabilities](https://silentzero.ooo/wiki/concepts/object-capabilities.html.md): **extends** with the earliest source on the page: the list-of-capabilities model, grant that can only narrow, and protected entry.
- [Robust Composition](https://silentzero.ooo/wiki/sources/2006-miller-robust-composition-towards.html.md): **confirms** that its model descends from this one; the source page cites both for explicit passing of authority.
- [Confused deputy](https://silentzero.ooo/wiki/concepts/confused-deputy.html.md): **extends**. The protected entry point, which gives a called procedure its own C-list plus one chosen capability of the caller, is an early form of the separation Hardy later argued for. Our reading; the article does not discuss misuse of a deputy's authority.

## For Silent Zero

The paper (Section 2.4) cites this article with Miller for "Authority must be passed explicitly, as capabilities". Confirmed for the explicit passing. The next sentence of the paper calls a capability an "unforgeable token"; the article does not use that word, and the property follows in the article from the supervisor's control of the C-lists. The paper's broker grants capabilities that are "attenuated, time-limited and revocable". Attenuation and erasure by the superior are found here; time limits are not. No design page changes state.

## Related pages

- [Confused deputy](https://silentzero.ooo/wiki/concepts/confused-deputy.html.md)
- [Object capabilities](https://silentzero.ooo/wiki/concepts/object-capabilities.html.md)
- [Robust Composition](https://silentzero.ooo/wiki/sources/2006-miller-robust-composition-towards.html.md)
