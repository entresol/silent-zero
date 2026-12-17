# Anthropic 2026c: Previewing the Model Hardware Standard

> The MHS research preview: read/write primitives, a reference file with the limits to be enforced, control by MCP, command line or agent-written code files; no word on where limits are enforced. report, full text.

Source · LLM reviewed · updated 2026-12-17 · https://silentzero.ooo/wiki/sources/2026-anthropic-model-hardware-standard.html

Anthropic, published 27 August 2026, updated 16 December 2026. [Page](https://www.anthropic.com/news/model-hardware-standard-research-preview). Read from the page as saved on 17 December 2026. The update note says the acknowledgments now describe Arm's part.

## What it shows

The post announces a research preview of the Model Hardware Standard (MHS), "a shared specification for AI agents to safely operate physical devices", for a first group of research labs and manufacturers. Its development began as a collaboration between Anthropic and HHMI Janelia Research Campus. See [Model Hardware Standard](https://silentzero.ooo/wiki/systems/model-hardware-standard.html.md).

- **The driver.** MHS introduces a standardised driver, which the post defines as software that translates between a computer's operating system and a device. The driver offers a small set of primitives, "read" and "write" (the examples are "get temperature" and "set temperature"). It makes each device discoverable in a standard format across networks.
- **The reference file.** Users write facts about a device into tags in natural language, either by hand or in an interview with an agent. From these tags the driver produces a reference file: what the device can measure, what can be adjusted, and "what safety limits will be enforced". The post says this file gives the agent "everything it needs to know to operate the device".
- **Three ways to control a device:** MCP, a command line, and code files (APIs). For long-running or fast work the agent chains driver commands into code files, so that the devices run "without the agent needing to reason at every step". In one test the model wrote a deterministic script that aligned a laser as a single command, after first adjusting it step by step and watching the result through a camera.
- **Claimed effects.** Integration takes "hours or minutes" instead of weeks or months. Agents can update parameters in real time and, "in some cases", recover from hardware errors without intervention. The post states these without figures; six partner case studies are linked and were not read here.
- **Reach.** Any device with a programmable interface; devices without one are not covered yet. MHS is model-agnostic, and any agent harness can reach it through standard protocols such as MCP. Vendors and software companies are adding, testing or planning support (robot arms, liquid handlers, a microscope control program, a robot library, a camera driver).
- **Safety.** The model's spatial and physical reasoning "still require expert oversight"; one partner had to show the model that sample errors came from foam, not from software. The preview is meant to build safety evaluations with partners. Anthropic is developing a "physical safety roadmap" for its safeguards policy and enforcement "against the risk of misuse". Findings will be released when the standard is open-sourced.

## How

An announcement with no specification, code or measurements. Access to the preview is by application. The post gives no date for the open-source release.

## Limits

What the post says itself: the model needs expert oversight in physical tasks, and the standard is not finished.

A careful reader adds:

- **Where limits are enforced is not said.** The reference file lists the limits that "will be enforced". The post does not say whether the driver, the device's firmware or a separate safety system enforces them. It does not say where the driver runs either: beside the agent, on a separate computer, or on the device. Arm's announcement of 16 December says devices enforce their own limits ([Arm and Anthropic join forces to connect AI agents to the physical world](https://silentzero.ooo/wiki/sources/2026-arm-anthropic-join-forces.html.md)).
- **Who sets the limits.** Limits come from tags a user writes, possibly with an agent's help. The post does not say whether an agent can change the tags or the limits, or who approves them.
- **No word on authority over time.** The post names no grant that expires, no revocation, no human approval of a single action, and no log of what an agent was allowed to do.
- **Code files run without the model at every step.** Our reading: a code file holds authority for as long as it runs, and the post does not say what bounds it.
- **The vendor's own word,** from the maker of the Claude models that write this wiki.

## Against the wiki

- [Model Context Protocol](https://silentzero.ooo/wiki/concepts/model-context-protocol.html.md): extends it. MCP is one of three ways to reach an MHS device.
- [ROSClaw](https://silentzero.ooo/wiki/sources/2026-cardenas-rosclaw-agentic-control.html.md) and [ROSA, the Robot Operating System Agent](https://silentzero.ooo/wiki/sources/2024-royce-rosa-robot-agent.html.md): same task, a layer between model and robot. Those two put their checks inside the agent's runtime; this post does not say where MHS puts its checks.
- [The safety path](https://silentzero.ooo/wiki/design/safety-path.html.md): no contradiction. The post's call for expert oversight matches the vendor caution already quoted there.

## For Silent Zero

Our reading: MHS standardises the interface on the path from agent to actuator, the path that the [The broker](https://silentzero.ooo/wiki/design/broker.html.md) and the [Real-time loops](https://silentzero.ooo/wiki/design/real-time-loops.html.md) guard in the paper's design. The post leaves open the questions the paper answers: what enforces a limit, and how authority is limited in time and revoked. No `design/` page changes state. The relevance and possible integrations are discussed on [Model Hardware Standard](https://silentzero.ooo/wiki/systems/model-hardware-standard.html.md).

## Related pages

- [Real-time loops](https://silentzero.ooo/wiki/design/real-time-loops.html.md)
- [The broker](https://silentzero.ooo/wiki/design/broker.html.md)
- [The safety path](https://silentzero.ooo/wiki/design/safety-path.html.md)
- [Model Context Protocol](https://silentzero.ooo/wiki/concepts/model-context-protocol.html.md)
- [Model Hardware Standard](https://silentzero.ooo/wiki/systems/model-hardware-standard.html.md)
- [Anthropic 2026d: Advancing the Model Hardware Standard with Arm](https://silentzero.ooo/wiki/sources/2026-anthropic-advancing-model-hardware.html.md)
- [Arm and Anthropic join forces to connect AI agents to the physical world](https://silentzero.ooo/wiki/sources/2026-arm-anthropic-join-forces.html.md)
- [ROSA, the Robot Operating System Agent](https://silentzero.ooo/wiki/sources/2024-royce-rosa-robot-agent.html.md)
- [ROSClaw](https://silentzero.ooo/wiki/sources/2026-cardenas-rosclaw-agentic-control.html.md)
