---
type: concept
status: reviewed
sources: [2026-iammongkol-access-control-verified, 1972-anderson-computer-security-technology, 2026-narisetty-adaptive-evaluation-out, 2026-chinaei-causality-laundering-denial, 2024-royce-rosa-robot-agent, 2026-cardenas-rosclaw-agentic-control, 2026-huang-agent-runs-ring]
glossary: Reference monitor
updated: 2026-12-12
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
- A verified gate in front of an application, deployed on [[sel4]], applies the idea to HTTP requests: a generated validator accepts a request exactly when a small decision function does (a statement that rests on unverified glue and a partly paper proof), and seL4 confines the unverified parts. The authors state that the seL4 configuration is not the fully verified one, and that they prove faithful enforcement of a policy, not that the policy is itself secure ([[2026-iammongkol-access-control-verified]], Table 6, §5). Our reading: it meets "small enough to be analysed" for a narrow policy language only.
- Agents that drive robots through [[ros|ROS]] check their own calls. NASA JPL's ROSA hides nodes and topics through blacklists and validates parameters in the agent's own runtime ([[2024-royce-rosa-robot-agent]]); ROSClaw checks every tool call in a hook of the agent runtime against velocity bounds and an allowlist, beside an e-stop that works regardless of the agent ([[2026-cardenas-rosclaw-agentic-control]], §III-F). Our reading: both meet "always invoked" only for calls that pass through the agent's own code; neither is tamper proof against a fault in that code.
- AaOS takes Anderson's three conditions as its goals and moves the monitor out of the agent: the agent runs as an untrusted program beneath a root daemon, and every effect crosses one process boundary, so a shell is mediated as well as a typed tool. The authors read three deployed coding CLIs as failing "complete mediation" because a write the file tool refuses goes through the shell. Their proofs cover a model of the rules, not the Rust code, and Linux stays in the trusted base ([[2026-huang-agent-runs-ring]], §2.2, §5). Our reading: it meets "always invoked" and "tamper proof" better than a hook inside the agent, and "small enough to be analysed" only for its model.

## Open questions

- Whether the third condition, as Anderson words it, asks for analysis and tests or for proof. His text uses both ("subject to analysis and tests", "capable of being proved to be correct", "tested (exhaustively if necessary)").
