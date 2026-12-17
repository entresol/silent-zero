# Arm and Anthropic join forces to connect AI agents to the physical world

> Arm’s side: owners decide what agents may request, “devices enforce their own safety limits”; Device Connect contributed; more in the first half of 2027. report, full text.

Source · Arm 2026 · LLM reviewed · updated 2026-12-17 · https://silentzero.ooo/wiki/sources/2026-arm-anthropic-join-forces.html

Arm Newsroom, 16 December 2026. [Page](https://newsroom.arm.com/news/arm-anthropic-model-hardware-standard). Read from the page as saved on 17 December 2026.

## What it shows

- **Device Connect in MHS.** Arm contributed its framework Device Connect ([Arm: Device Connect](https://silentzero.ooo/wiki/sources/nd-arm-device-connect.html.md)) to [MHS](https://silentzero.ooo/wiki/systems/model-hardware-standard.html.md). According to the post it brings three things: a common way to describe device capabilities, discovery and coordination across a network, and "security controls that let device owners specify which actions an agent may request".
- **The split of trust.** The post states it twice. First: "Equipment owners decide which agents can connect and what actions they can request, while devices enforce their own safety limits." A quoted Arm executive later repeats it: operators decide what agents can ask, and each device enforces its own limits.
- **A safety system in control.** A maker of collaborative robot arms has shown agents writing robot programs through MHS and plans agentic control as an option in its robot software. The post says MHS "will enable" agents to request actions "while the safety system remains in control", of this planned integration.
- **Partners.** AWS connects MHS with its agent toolkit, its agent runtime and its IoT messaging service. Infineon enables MHS on its chips, NXP is exploring it for its AI software, and Oracle has joined the preview to explore cloud orchestration of robots.
- **Next.** The security work and controls "complemented the safeguards built into AI models". More is to come "in the first half of 2027".

## How

A press release with quotations and partner statements; no specification, code or measurements.

## Limits

A careful reader adds:

- **"Request" and "enforce" without a mechanism.** The post does not say how a device enforces its limits: in firmware, in a separate safety controller, or in the driver. It does not say how an owner's decision binds an agent's identity either. The code of Device Connect, read in part, has permission rules that are opt-in, with the caller naming itself ([Arm: Device Connect](https://silentzero.ooo/wiki/sources/nd-arm-device-connect.html.md)).
- **Nothing on time.** No grant that expires, no revocation and no log of grants appear.
- **Partner statements** are plans and explorations in the partners' words.

## Against the wiki

- [Anthropic 2026c: Previewing the Model Hardware Standard](https://silentzero.ooo/wiki/sources/2026-anthropic-model-hardware-standard.html.md): extends it. It is the first source in the wiki to say where MHS puts the limits (on the device) and the permissions (with the owner).
- [The safety path](https://silentzero.ooo/wiki/design/safety-path.html.md): confirms the split there from industry's side. The agent requests, and the safety system "remains in control", in the post's words about a planned integration. Our reading: that implies a safety system outside the agent's control; the post does not say so.

## For Silent Zero

Our reading: the post's split matches the paper's division of [The broker](https://silentzero.ooo/wiki/design/broker.html.md) and loop, with owners deciding what an agent may request and devices enforcing limits. It leaves open what the paper's design adds: proven isolation of the enforcing part, grants limited in time and revocable, and an approval path the agent cannot imitate. Discussed on [Model Hardware Standard](https://silentzero.ooo/wiki/systems/model-hardware-standard.html.md). No `design/` page changes state.

## Related pages

- [The broker](https://silentzero.ooo/wiki/design/broker.html.md)
- [The safety path](https://silentzero.ooo/wiki/design/safety-path.html.md)
- [Model Hardware Standard](https://silentzero.ooo/wiki/systems/model-hardware-standard.html.md)
- [Anthropic 2026c: Previewing the Model Hardware Standard](https://silentzero.ooo/wiki/sources/2026-anthropic-model-hardware-standard.html.md)
- [Anthropic 2026d: Advancing the Model Hardware Standard with Arm](https://silentzero.ooo/wiki/sources/2026-anthropic-advancing-model-hardware.html.md)
- [Arm: Device Connect](https://silentzero.ooo/wiki/sources/nd-arm-device-connect.html.md)
