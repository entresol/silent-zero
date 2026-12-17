---
type: system
status: reviewed
sources: [2026-anthropic-model-hardware-standard, 2026-anthropic-advancing-model-hardware, 2026-arm-anthropic-join-forces, nd-arm-device-connect]
short: Standard interface for agents to run devices
abbr: MHS
updated: 2026-12-17
---

# Model Hardware Standard

The Model Hardware Standard (MHS) is a specification through which AI agents discover and operate physical devices: lab instruments, machines, robot arms, sensors. It is co-developed by Anthropic, Arm and HHMI Janelia Research Campus. A standard driver gives every device the same primitives, "read" and "write", and a reference file that lists what the device measures, what can be set and "what safety limits will be enforced" ([[2026-anthropic-model-hardware-standard]]). Agents reach it through MCP, a command line or code files they write themselves.

## State, December 2026

- **Research preview** since 27 August 2026, with access by application for research labs, manufacturers and other stakeholders across science and industry ([[2026-anthropic-model-hardware-standard]]).
- **Arm** joined as co-developer, announced on 16 December 2026. It contributed its framework Device Connect and helped build the networking for fleets of devices, and MHS can run on the chip inside a temperature sensor ([[2026-anthropic-advancing-model-hardware]], [[2026-arm-anthropic-join-forces]]).
- **Adoption** so far is announced plans, tests and single demonstrations, in the vendors' words: robot-arm makers, lab automation, chip makers, cloud agent toolkits, a robotics library and a single-board computer maker ([[2026-anthropic-model-hardware-standard]], [[2026-anthropic-advancing-model-hardware]], [[2026-arm-anthropic-join-forces]]).
- **More details** are promised for the first half of 2027 ([[2026-arm-anthropic-join-forces]]).

## Licence and code

MHS is to become open source. No specification, code or date has been published. Device Connect, Arm's contribution, is public under Apache-2.0 at [arm/device-connect](https://github.com/arm/device-connect) ([[nd-arm-device-connect]]).

## How it limits an agent, as far as published

- **Limits are set per device** and listed in its reference file. Arm says "devices enforce their own safety limits" ([[2026-arm-anthropic-join-forces]]). No source says what does the enforcing: firmware, a separate safety controller or the driver.
- **Permissions:** owners decide which agents may connect and which actions they may request ([[2026-arm-anthropic-join-forces]]). In the part of Device Connect's code read, the rules are per device and per function. They are opt-in, applied by the registry to discovery, and keyed to an id the caller supplies. A flag for human approval exists, but the reading found no code that acts on it ([[nd-arm-device-connect]]).
- **Oversight:** Anthropic says the model's physical reasoning still needs expert oversight, and it plans safety evaluations with its partners and is developing a physical safety roadmap for its safeguards policy ([[2026-anthropic-model-hardware-standard]]).
- **Not mentioned in any source:** grants that expire, revocation, an approval path the agent cannot imitate, and a log of what an agent was allowed to do.

## What it means for zOS

This section is our reading. It is not a decision of the project.

**Relevance.** MHS standardises the interface on the path from agent to actuator. That is the path the paper's [[broker]] and [[real-time-loops|loops]] guard (paper, Sections 3 and 4). The two do not compete; MHS sits one layer above. Its public split matches the paper's split of authority and motion: owners decide what an agent may request, and devices enforce their limits ([[safety-path]]). MHS leaves open what the paper's design is about:

- what enforces a limit, and whether the agent's side can reach it;
- authority that ends by itself and can be revoked, which the paper requires of the broker's capabilities;
- an approval request the agent cannot word or imitate (paper, Section 5);
- a record of every grant (paper, Section 6).

Many devices will face the question of who enforces the limit in the reference file, if MHS spreads as announced. A system that answers it with a proof underneath has a place to stand. If MHS answers it well itself, part of zOS's case gets weaker; which of the two holds cannot be known before the specification is published.

**Possible integrations.** These are options to discuss, not plans.

1. **zOS as an MHS device.** A zOS system offers MHS outwards. Its "write" commands do not drive the device directly. They become requests to the broker, which grants a lease, and the loop enforces the limits. MHS stays the interface, and zOS is the enforcement underneath.
2. **The reference file as a policy source.** The limits listed in a device's reference file could feed the loop's envelope. The tags are written by a user, possibly with an agent's help ([[2026-anthropic-model-hardware-standard]]). So an envelope taken from them would need a person to approve it on a path the agent does not control. Otherwise the agent sets its own limits.
3. **Code files under one lease.** A code file runs "without the agent needing to reason at every step". Our reading: it is an action under way, and the paper names defining revocation for actions under way as a task for the broker (Section 5). One lease could cover the whole program, so that revoking the lease stops the program.
4. **MCP towards the agent.** MHS already offers MCP as one of its paths. A broker that speaks MCP outwards would meet agents where they are ([[model-context-protocol]]).
5. **An MHS endpoint on a small device.** According to Anthropic, MHS can run on the chip inside a temperature sensor ([[2026-anthropic-advancing-model-hardware]]). On a zOS robot such an endpoint could sit in its own protection domain beside the loop, with no path to the motors.

## Related

[[model-context-protocol]], [[broker]], [[safety-path]], [[reference-monitor]], [[object-capabilities]], [[2026-cardenas-rosclaw-agentic-control]], [[2024-royce-rosa-robot-agent]], [[ros]].

## Open questions

- What enforces an MHS device's limits, and on what it runs. Arm promises more for the first half of 2027; no source says whether that will answer it.
- Whether the specification will contain grants that expire and revocation, or leave them to the integrator.
- Whether the ACL calls and the approval flag in Device Connect are used elsewhere in MHS, beyond the code read.
- Whether zOS should take part in the preview or wait for the open specification, a question for the team.
