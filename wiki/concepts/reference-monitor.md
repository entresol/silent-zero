---
type: concept
status: reviewed
sources: [1972-anderson-computer-security-technology, 2026-narisetty-adaptive-evaluation-out, 2026-chinaei-causality-laundering-denial]
glossary: Reference monitor
updated: 2026-12-01
---

# Reference monitor

The mechanism that checks every access a running program makes against what is authorized. Anderson's 1972 study for the U.S. Air Force defines it, drawing on earlier capability work, and sets three conditions: tamper proof, always invoked, and small enough to be analysed and tested ([[1972-anderson-computer-security-technology]], §3.4). The implementation, in his words the reference validation mechanism, combines hardware and software.

## What the conditions mean

- **Tamper proof.** If the mechanism can be altered, its integrity cannot be guaranteed and no certification could follow (§3.4).
- **Always invoked.** It applies to all programs, the operating system included (§3.4).
- **Small enough to be analysed and tested.** The report says this amounts to saying it can be proved correct (§3.4). Gathering the controls in one small part focuses the concern for the rest of the system on the access it is authorized to have (§4.1.1); the certification passage adds that the whole operating system then need not be certified (§7.5).

## State, December 2026

- The three conditions are the reason the paper keeps the trusted part small (Section 1). Our reading: [[sel4]] is a kernel whose size allowed a proof of [[functional-correctness]]; [[broker]] is the place where the same demand falls on zOS's decisions about authority.
- The term is now used for defences around language-model agents. A 2026 systematization reads CaMeL, FIDES, Progent and others as reference monitors, integrity labels and least privilege ([[2026-narisetty-adaptive-evaluation-out]]). Another 2026 paper proposes an "Agentic Reference Monitor" as a proxy on every tool call ([[2026-chinaei-causality-laundering-denial]]). Our reading: these proxies meet "always invoked" only if the agent has no other path to the tools; the sources on those pages say what they test.

## Open questions

- Whether the third condition, as Anderson words it, asks for analysis and tests or for proof. His text uses both ("subject to analysis and tests", "capable of being proved to be correct", "tested (exhaustively if necessary)").
