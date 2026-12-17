# Model Hardware Standard

> The Model Hardware Standard (MHS): one driver interface through which agents discover and operate lab and factory devices; limits per device, enforcer not named; Arm’s Device Connect inside; research preview, no specification yet.

System · LLM reviewed · updated 2026-12-17 · 4 sources · https://silentzero.ooo/wiki/systems/model-hardware-standard.html

The Model Hardware Standard (MHS) is a specification through which AI agents discover and operate physical devices: lab instruments, machines, robot arms, sensors. It is co-developed by Anthropic, Arm and HHMI Janelia Research Campus. A standard driver gives every device the same primitives, "read" and "write", and a reference file that lists what the device measures, what can be set and "what safety limits will be enforced" ([Anthropic 2026c: Previewing the Model Hardware Standard](https://silentzero.ooo/wiki/sources/2026-anthropic-model-hardware-standard.html.md)). Agents reach it through MCP, a command line or code files they write themselves.

## State, December 2026

- **Research preview** since 27 August 2026, with access by application for research labs, manufacturers and other stakeholders across science and industry ([Anthropic 2026c: Previewing the Model Hardware Standard](https://silentzero.ooo/wiki/sources/2026-anthropic-model-hardware-standard.html.md)).
- **Arm** joined as co-developer, announced on 16 December 2026. It contributed its framework Device Connect and helped build the networking for fleets of devices, and MHS can run on the chip inside a temperature sensor ([Anthropic 2026d: Advancing the Model Hardware Standard with Arm](https://silentzero.ooo/wiki/sources/2026-anthropic-advancing-model-hardware.html.md), [Arm and Anthropic join forces to connect AI agents to the physical world](https://silentzero.ooo/wiki/sources/2026-arm-anthropic-join-forces.html.md)).
- **Adoption** so far is announced plans, tests and single demonstrations, in the vendors' words: robot-arm makers, lab automation, chip makers, cloud agent toolkits, a robotics library and a single-board computer maker ([Anthropic 2026c: Previewing the Model Hardware Standard](https://silentzero.ooo/wiki/sources/2026-anthropic-model-hardware-standard.html.md), [Anthropic 2026d: Advancing the Model Hardware Standard with Arm](https://silentzero.ooo/wiki/sources/2026-anthropic-advancing-model-hardware.html.md), [Arm and Anthropic join forces to connect AI agents to the physical world](https://silentzero.ooo/wiki/sources/2026-arm-anthropic-join-forces.html.md)).
- **More details** are promised for the first half of 2027 ([Arm and Anthropic join forces to connect AI agents to the physical world](https://silentzero.ooo/wiki/sources/2026-arm-anthropic-join-forces.html.md)).

## Licence and code

MHS is to become open source. No specification, code or date has been published. Device Connect, Arm's contribution, is public under Apache-2.0 at [arm/device-connect](https://github.com/arm/device-connect) ([Arm: Device Connect](https://silentzero.ooo/wiki/sources/nd-arm-device-connect.html.md)).

## How it limits an agent, as far as published

- **Limits are set per device** and listed in its reference file. Arm says "devices enforce their own safety limits" ([Arm and Anthropic join forces to connect AI agents to the physical world](https://silentzero.ooo/wiki/sources/2026-arm-anthropic-join-forces.html.md)). No source says what does the enforcing: firmware, a separate safety controller or the driver.
- **Permissions:** owners decide which agents may connect and which actions they may request ([Arm and Anthropic join forces to connect AI agents to the physical world](https://silentzero.ooo/wiki/sources/2026-arm-anthropic-join-forces.html.md)). In the part of Device Connect's code read, the rules are per device and per function. They are opt-in, applied by the registry to discovery, and keyed to an id the caller supplies. A flag for human approval exists, but the reading found no code that acts on it ([Arm: Device Connect](https://silentzero.ooo/wiki/sources/nd-arm-device-connect.html.md)).
- **Oversight:** Anthropic says the model's physical reasoning still needs expert oversight, and it plans safety evaluations with its partners and is developing a physical safety roadmap for its safeguards policy ([Anthropic 2026c: Previewing the Model Hardware Standard](https://silentzero.ooo/wiki/sources/2026-anthropic-model-hardware-standard.html.md)).
- **Not mentioned in any source:** grants that expire, revocation, an approval path the agent cannot imitate, and a log of what an agent was allowed to do.

## What it means for Silent Zero

This section is our reading. It is not a decision of the project.

**Relevance.** MHS standardises the interface on the path from agent to actuator. That is the path the paper's [The broker](https://silentzero.ooo/wiki/design/broker.html.md) and [loops](https://silentzero.ooo/wiki/design/real-time-loops.html.md) guard (paper, Sections 3 and 4). The two do not compete; MHS sits one layer above. Its public split matches the paper's split of authority and motion: owners decide what an agent may request, and devices enforce their limits ([The safety path](https://silentzero.ooo/wiki/design/safety-path.html.md)). MHS leaves open what the paper's design is about:

- what enforces a limit, and whether the agent's side can reach it;
- authority that ends by itself and can be revoked, which the paper requires of the broker's capabilities;
- an approval request the agent cannot word or imitate (paper, Section 5);
- a record of every grant (paper, Section 6).

Many devices will face the question of who enforces the limit in the reference file, if MHS spreads as announced. A system that answers it with a proof underneath has a place to stand. If MHS answers it well itself, part of Silent Zero's case gets weaker; which of the two holds cannot be known before the specification is published.

**Possible integrations.** These are options to discuss, not plans.

1. **Silent Zero as an MHS device.** A Silent Zero system offers MHS outwards. Its "write" commands do not drive the device directly. They become requests to the broker, which grants a lease, and the loop enforces the limits. MHS stays the interface, and Silent Zero is the enforcement underneath.
2. **The reference file as a policy source.** The limits listed in a device's reference file could feed the loop's envelope. The tags are written by a user, possibly with an agent's help ([Anthropic 2026c: Previewing the Model Hardware Standard](https://silentzero.ooo/wiki/sources/2026-anthropic-model-hardware-standard.html.md)). So an envelope taken from them would need a person to approve it on a path the agent does not control. Otherwise the agent sets its own limits.
3. **Code files under one lease.** A code file runs "without the agent needing to reason at every step". Our reading: it is an action under way, and the paper names defining revocation for actions under way as a task for the broker (Section 5). One lease could cover the whole program, so that revoking the lease stops the program.
4. **MCP towards the agent.** MHS already offers MCP as one of its paths. A broker that speaks MCP outwards would meet agents where they are ([Model Context Protocol](https://silentzero.ooo/wiki/concepts/model-context-protocol.html.md)).
5. **An MHS endpoint on a small device.** According to Anthropic, MHS can run on the chip inside a temperature sensor ([Anthropic 2026d: Advancing the Model Hardware Standard with Arm](https://silentzero.ooo/wiki/sources/2026-anthropic-advancing-model-hardware.html.md)). On a Silent Zero robot such an endpoint could sit in its own protection domain beside the loop, with no path to the motors.

## Related

[Model Context Protocol](https://silentzero.ooo/wiki/concepts/model-context-protocol.html.md), [The broker](https://silentzero.ooo/wiki/design/broker.html.md), [The safety path](https://silentzero.ooo/wiki/design/safety-path.html.md), [Reference monitor](https://silentzero.ooo/wiki/concepts/reference-monitor.html.md), [Object capabilities](https://silentzero.ooo/wiki/concepts/object-capabilities.html.md), [ROSClaw](https://silentzero.ooo/wiki/sources/2026-cardenas-rosclaw-agentic-control.html.md), [ROSA, the Robot Operating System Agent](https://silentzero.ooo/wiki/sources/2024-royce-rosa-robot-agent.html.md), [ROS and ROS 2](https://silentzero.ooo/wiki/systems/ros.html.md).

## Open questions

- What enforces an MHS device's limits, and on what it runs. Arm promises more for the first half of 2027; no source says whether that will answer it.
- Whether the specification will contain grants that expire and revocation, or leave them to the integrator.
- Whether the ACL calls and the approval flag in Device Connect are used elsewhere in MHS, beyond the code read.
- Whether Silent Zero should take part in the preview or wait for the open specification, a question for the team.

## Sources

- [Anthropic 2026c: Previewing the Model Hardware Standard](https://silentzero.ooo/wiki/sources/2026-anthropic-model-hardware-standard.html.md)
- [Anthropic 2026d: Advancing the Model Hardware Standard with Arm](https://silentzero.ooo/wiki/sources/2026-anthropic-advancing-model-hardware.html.md)
- [Arm and Anthropic join forces to connect AI agents to the physical world](https://silentzero.ooo/wiki/sources/2026-arm-anthropic-join-forces.html.md)
- [Arm: Device Connect](https://silentzero.ooo/wiki/sources/nd-arm-device-connect.html.md)

## Related pages

- [Real-time loops](https://silentzero.ooo/wiki/design/real-time-loops.html.md)
- [The broker](https://silentzero.ooo/wiki/design/broker.html.md)
- [The safety path](https://silentzero.ooo/wiki/design/safety-path.html.md)
- [Model Context Protocol](https://silentzero.ooo/wiki/concepts/model-context-protocol.html.md)
- [Object capabilities](https://silentzero.ooo/wiki/concepts/object-capabilities.html.md)
- [Reference monitor](https://silentzero.ooo/wiki/concepts/reference-monitor.html.md)
- [ROS and ROS 2](https://silentzero.ooo/wiki/systems/ros.html.md)
- [ROSA, the Robot Operating System Agent](https://silentzero.ooo/wiki/sources/2024-royce-rosa-robot-agent.html.md)
- [ROSClaw](https://silentzero.ooo/wiki/sources/2026-cardenas-rosclaw-agentic-control.html.md)
