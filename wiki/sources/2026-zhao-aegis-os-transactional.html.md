# Aegis OS

> Aegis OS: copy-on-write shadow workspaces, a commit gate and an egress proxy for coding agents; prompts 45–57% to under 4%, 80 own attacks 100% to 0%. test, read in part.

Source · Zhao 2026 · LLM reviewed · updated 2026-12-06 · https://silentzero.ooo/wiki/sources/2026-zhao-aegis-os-transactional.html

Hui Zhao (Heurion Research), "Aegis OS: A Transactional Multi-Tenant Operating System Runtime for Eliminating Authorization Fatigue in Autonomous Coding Agents", arXiv 2611.08516v1 [cs.OS], 22 October 2026. 19 pages, preprint, no venue named. [arXiv](https://arxiv.org/abs/2611.08516). Read in part: the abstract, §1, the discussion (§6), the related work, Tables 1, 3, 12 and 13; the design sections (§3) and the other experiments were skimmed.

## What it shows

- **The problem (§1.1).** The author says a typical 30-step coding task invokes 13 to 18 state-changing operations, and that confirmation prompts would fall on 45% to 57% of tool calls in the benchmark trajectories (§5) break the work into short streaks and train people to approve without reading. The alternative, an unconfined "YOLO" mode, leaves the live working tree open to an indirect prompt injection.
- **The idea (§1.2).** Do not ask at every action; ask at the boundary where work leaves the sandbox. Each task runs as a three-step transaction: a copy-on-write shadow of the repository (0.7 to 6.3 ms on Apple's APFS), free work inside the shadow in a kernel sandbox with no prompts, and a commit gate that merges into the live tree after one human approval or under a time-bounded lease.
- **The runtime (§1.3, §3).** A Rust runtime exposed over [MCP](https://silentzero.ooo/wiki/concepts/model-context-protocol.html.md) and Google's Agent2Agent protocol. Each agent runs under macOS Seatbelt or Linux Bubblewrap; an egress proxy injects secrets the agent only sees as placeholders, binds each secret to a domain, method and path prefix and scans outgoing payloads. A policy engine is named "Cedar-inspired" (§3.4).
- **Prompts and attacks (abstract, Table 1, §5).** In 50 replayed trajectories the prompt rate falls from 45.3% to 57.3% (allowlist and per-mutation prompting) to 3.33% with a per-task gate or 0.07% under a one-hour lease (Table 3, Table 1). In 52 real session transcripts from one engineering organisation (28,087 tool calls) it falls from 53.31% under per-mutation prompting to 1.12% under a scoped lease (abstract). Attack success falls from 100% to 0% across 80 attacks in eight categories, on macOS and Linux.
- **Ablation (Table 12).** With one component switched off in a test build, the attacks of the categories it guards succeed 10 of 10 times (5 of 10 for the cross-tenant gate), and the others stay at zero.

## How

A Rust implementation with an open-source repository and a benchmark suite (Appendix A and the arXiv page). Latencies come from one Apple Silicon workstation, the Linux numbers from a virtual machine on it (§6).

## Limits

The author states these (§6).

- The real-trace corpus comes from a single engineering organisation.
- The 80 attacks were constructed for the eight categories (the paper does not say by whom); the unconfined column is 100% by construction and the ablation's clean diagonal is partly by design. The evidence shows that each mechanism works as specified, "not that no unmodeled kernel or toolchain bypass exists".
- Two residuals on egress: an agent that may legitimately write to an endpoint can still send out source code or encoded strings that match no secret pattern, and inspecting HTTPS tunnels needs a local certificate authority.
- Indirect poisoning of source files that later run on the host outside the runtime stays open; the lease refuses silent commits that touch hooks, CI files and build entry points.
- Landlock, seccomp-bpf and a micro-VM driver are future work; macOS's `sandbox-exec` is a legacy interface; the Linux sandbox needs unprivileged user namespaces.

A careful reader adds the following (inference). The design is a policy layer on an ordinary operating system, so its security rests on Seatbelt, Bubblewrap and the host kernel, which the paper does not verify; a model that judges itself is not part of the defence, and the paper says it does not embed language-model planners. It has no peer review stated.

## Against the wiki

- [Agent operating systems](https://silentzero.ooo/wiki/concepts/agent-operating-systems.html.md): **extends**. A design that authorises at workspace boundaries on a conventional host, next to [OpenShell](https://silentzero.ooo/wiki/systems/openshell.html.md) and [Microsoft Execution Containers (MXC)](https://silentzero.ooo/wiki/systems/mxc.html.md); our reading: unlike them it comes with an attack test, one constructed for the paper.
- [Confused deputy](https://silentzero.ooo/wiki/concepts/confused-deputy.html.md): **confirms**. The egress section treats the same-domain case (a token bound to a host used for another path) with path canonicalisation and per-secret method and path rules, and names the residual.
- [Prompt injection](https://silentzero.ooo/wiki/concepts/prompt-injection.html.md): **extends** with a sandbox-level defence that does not depend on the model; its numbers rest on the author's own attacks.

## For Silent Zero

- [The broker](https://silentzero.ooo/wiki/design/broker.html.md): **bears on, no change of state**. A lease that lets validated work commit without a prompt is close to the broker's bounded grants; the paper's commit gate is a human or lease decision at a boundary.
- [The static system](https://silentzero.ooo/wiki/design/static-system.html.md): **no bearing**. The substrate is a conventional host.

## Related pages

- [The broker](https://silentzero.ooo/wiki/design/broker.html.md)
- [The static system](https://silentzero.ooo/wiki/design/static-system.html.md)
- [Agent operating systems](https://silentzero.ooo/wiki/concepts/agent-operating-systems.html.md)
- [Confused deputy](https://silentzero.ooo/wiki/concepts/confused-deputy.html.md)
- [Model Context Protocol](https://silentzero.ooo/wiki/concepts/model-context-protocol.html.md)
- [Prompt injection](https://silentzero.ooo/wiki/concepts/prompt-injection.html.md)
- [Microsoft Execution Containers (MXC)](https://silentzero.ooo/wiki/systems/mxc.html.md)
- [OpenShell](https://silentzero.ooo/wiki/systems/openshell.html.md)
