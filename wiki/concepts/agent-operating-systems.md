---
type: concept
status: reviewed
sources: [2026-zhao-aegis-os-transactional, 2026-hubbard-agentos-operating-system, 2026-bower-cohesix-research-operating, 2022-google-announcing-kataos-sparrow, 2026-zou-agentkernel-trust-native, 2026-zhao-agenticos-intent-oriented, 2026-zhang-agent-libos-runtime, 2026-ke-quine-realizing-llm, 2026-steinder-towards-agent-operating, nd-nvidia-openshell-overview, 2026-red-hat-beyond-container-boundaries, 2026-microsoft-windows-platform-security-agents, 2026-microsoft-execution-containers-policy-driven, 2026-microsoft-windows-security-ignite-2026, 2026-zhao-agate-capability-microkernels, 2026-li-formal-methods-harness, 2026-chen-typego-os-runtime, 2026-mohammadi-irreversibility-budget, 2026-zheng-llm-agent-capabilities, 2026-lourenco-securing-agentic-ai, 2026-wang-agentic-os-kernel, 2026-alhindi-taming-ai-agents, 2026-huang-agent-runs-ring, 2026-qu-agentsos-bare-metal-rust, 2026-goo-resource-not-list, 2026-sharma-agent-operating-system-layer]
short: OS-layer designs that bound what agents may do
updated: 2026-12-25
---

# Agent operating systems

Designs that give language-model agents a runtime in which the operating-system layer, not the agent or an application framework, limits what the agent may do. The wiki's sources show a spread, from a kernel of its own to a library inside a Python process.

## State, November 2026

| Design | Where it sits | How it limits an agent | Evidence |
| --- | --- | --- | --- |
| [[agentos]] | seL4 with user-mode drivers, Linux and FreeBSD as guests | agents meant as untrusted clients; agent services not in the booted image | README, tested under QEMU |
| [[cohesix]] | seL4 target beside a host that runs the models | a Queen decides what workers may do; target-side checks | landing page only |
| [[kataos]] | seL4 and Rust for embedded machine-learning devices, 2022 | static components with a Rust root server; announcement describes no agent mechanism | announcement |
| [[2026-zou-agentkernel-trust-native]] | a conventional host kernel with an external monitor | capabilities that delegation can only narrow, labels on memory | design, proofs deferred |
| [[2026-zhao-agenticos-intent-oriented]] | a hypervisor or trusted-execution domain | a declared intent decides which semantic calls exist at all | conceptual, no implementation |
| [[2026-zhang-agent-libos-runtime]] | a library in a Python process on a host | typed capabilities, task ceilings and label checks at every primitive | own test suites, one model |
| [[2026-ke-quine-realizing-llm]] | processes of an ordinary POSIX system | what the kernel gives any process; no capability model | feasibility runs |
| [[2026-wang-agentic-os-kernel]] | Linux kernel with an add-on patch; the planner is a language model in a separate component | an intent is turned into a plan of micro-syscalls; each has argument checks modelled on the syscall checks; plans pass a loop-termination check | implementation on Linux, measured for accuracy and speed; no attack test in the text read |
| [[2026-alhindi-taming-ai-agents]] | seL4 with Microkit and LionsOS, in QEMU (Arm) | one protection domain per agent and per tool; calls and handoffs only over kernel-checked channels and memory mappings; a badge names the caller; the team's authority read from the capDL specification before boot | preprint; running prototype, one model, a team of five agents; AgentDojo attacks 48% to 7%; not a verified build |
| [[2026-zhao-aegis-os-transactional]] | a Rust runtime on macOS or Linux, over MCP and Agent2Agent | each agent task in a copy-on-write shadow workspace under Seatbelt or Bubblewrap; a commit gate (a human or a time-bounded lease) at the boundary to the live tree; an egress proxy that injects secrets and scans payloads | preprint; the author's own 80 attacks (100% to 0%), one organisation's session traces; no verification |
| [[2026-huang-agent-runs-ring]] | unmodified Linux; the agent is an untrusted ring-3 program beneath a root daemon | every effect mediated at the process boundary on typed arguments; irreversible effects held in an outbox until commit; capabilities fixed at task creation that only shrink; a taint gate and a hash-chained log | preprint; five invariants proved on a model and checked in Alloy and TLA+, a fuzzer on the Rust kernel; the authors' attacks (25 of 50 to 0 with one model, none succeed on five), AgentDojo 4 of 60 to 0 at 19 to 11 of 20 tasks done; proofs not connected to the code |
| [[2026-qu-agentsos-bare-metal-rust]] | a from-scratch Rust kernel for x86-64, with Linux binaries in a ring-3 compatibility domain | agents and their wake-ups as kernel objects; generated assembly fragments run natively after a verifier and software fault isolation; aimed at one user or a cooperating team | preprint; speed and memory measured on Terminal-Bench and a replayed trace; no attack test, no formal proof (our reading of the text read) |
| [[agate]] | an AArch64 capability microkernel of its own, in seL4's tradition | capabilities with cascading revocation, kernel-stamped identity on IPC, a userspace trusted broker, deadlines for user responses | short paper; unit tests, one CPU under QEMU; no verification |
| [[specos]] | a verified microkernel (seL4 or HongMeng) beneath | AI-generated logic verified before its intents are carried out; relational state | design paper, no implementation reported |
| [[typego]] | a Python runtime on a robot's host | per-task processes, a Skill Kernel that arbitrates actuators, a reflex layer, asynchronous planning | early prototype on one quadruped; isolation only as future work |
| [[intentcap]] | a conventional host with tool hooks and eBPF | single-use capability leases composed from four context sources, checked outside the model | short paper, replayed events; and a vision paper from Lisbon on the same idea |
| [[openshell]] | Linux (Landlock, seccomp, network namespaces) and, through MXC, Windows | a policy per sandbox; outbound traffic denied until a rule allows it; credentials as placeholders | documentation and a vendor post; Developer Preview in OpenShift AI 3.5 |
| [[mxc]] | Windows, macOS and Linux with the platform's own process sandbox, plus session and WSL backends on Windows and a MicroVM backend (Windows and Linux, experimental) | a declared policy per workload for files, network, process and UI, enforced outside the agent | vendor posts; generally available as of 7 October 2026 |

Four of the eighteen build on seL4 (the three above and [[2026-alhindi-taming-ai-agents]], the one of them for which the sources read report an attack measurement), Agate is a capability microkernel of its own and SpecOS would sit on one, the others on a host kernel, a hypervisor or an ordinary process model; AaOS is one of the Linux-hosted ones, and AgentsOS replaces the host kernel with an agent-centred Rust kernel of its own. The paper makes the remark that none of the designs it names has real-time control as its aim, and it does not name Quine; it holds for AgenticOS, Agent libOS and Quine as read here; for [[agentos]] whether it has a real-time aim is open. The pages read on OpenShell and MXC name none either. Among the newer ones, TypeGo and SpecOS name real-time control as an aim: TypeGo in a Python runtime with no proved bound, SpecOS as a design with no implementation reported; Agate has a deadline scheduler for user responses, which is not a control loop.

- IBM researchers argue for an "Agent-OS" for enterprise deployments with 13 platform primitives; their prototype, rossoctl, is a Kubernetes control plane with sidecars, authorization and an MCP gateway ([[model-context-protocol]]), limited to cloud and datacentre deployments. The paper reports no measurements and has no verified component ([[2026-steinder-towards-agent-operating]]).

- The two industry sandboxes, [[openshell]] and [[mxc]], are products, not research designs: both are described by their vendors only, with no proof, audit or evaluation in the sources read. MXC says it is generally available and OpenShell is a Developer Preview in one distribution. NVIDIA has integrated OpenShell into MXC ([[2026-microsoft-execution-containers-policy-driven]]).

## What they share

- The agent and the model are untrusted, and the check sits outside the model, in the designs that have one.
- Most bind authority to something finer than a user, a declared task, a capability or a ceiling; Quine has no capability model, and the KataOS announcement describes none.
- Four more come from the AgenticOS workshop at SOSP 2026 and are short design, prototype or vision papers: [[agate]], [[specos]], [[typego]] and [[intentcap]] with its neighbour ([[2026-zhao-agate-capability-microkernels]], [[2026-li-formal-methods-harness]], [[2026-chen-typego-os-runtime]], [[2026-zheng-llm-agent-capabilities]], [[2026-lourenco-securing-agentic-ai]]). [[2026-mohammadi-irreversibility-budget]] adds a component rather than a system: a ledger of cumulative irreversible exposure, kept by a trusted runtime below the agents.
- OpenShell and MXC grant by resource, such as a path, an endpoint, a binary, a method or a network destination; the pages read do not describe a grant bound to the recipient and data of one call (OpenShell's HTTP rules look at the URL path, method and headers of each request, which is a narrower thing).
- AgenticOS requires that every external effect be recorded, and Agent libOS records the effects that pass through its primitives.

- AOS-0002 by the authors of the AOS reference architecture is a specification, not a system: four layers (control, runtime, system services, infrastructure), of which only the first two belong to AOS, and operating systems and hardware are outside it. It states that delegation may only narrow and that a policy conflict with no safe intersection must end in denial or escalation. It reports no measurement or proof in the parts read ([[2026-sharma-agent-operating-system-layer]]).

- A workshop paper on automated science, [[2026-goo-resource-not-list]], asks how much review a design places on one person. Its authors say three agent OS proposals they compared provide for approval but do not record that load, and propose five interface requirements, among them expiring delegation, which has no verified basis in their application NOS. Our reading: the other designs on this page were not part of that comparison, and none of their sources read here states such a criterion. The paper tests no attack such as prompt injection.

## Open questions

- Which of them could carry a proof. Those on seL4 have a verified kernel under them in some configurations, and the agent-facing parts are not covered by that proof. See [[kernel]], [[broker]] and, for designs that do the broker's job, [[agent-authority-designs]].
- How any of them treats a deadline. See [[real-time-loops]].
