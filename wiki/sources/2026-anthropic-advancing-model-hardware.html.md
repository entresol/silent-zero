# Anthropic 2026d: Advancing the Model Hardware Standard with Arm

> Arm joins MHS as co-developer: fleets of devices for “authorized agents”, MHS on a sensor’s microcontroller, vendor plans. report, full text.

Source · LLM reviewed · updated 2026-12-17 · https://silentzero.ooo/wiki/sources/2026-anthropic-advancing-model-hardware.html

Anthropic, 16 December 2026. [Page](https://www.anthropic.com/news/model-hardware-standard-arm). Read from the page as saved on 17 December 2026.

## What it shows

- **Arm as co-developer.** Anthropic and HHMI Janelia have worked with Arm for the past year. Arm is "a leading co-developer" of [MHS](https://silentzero.ooo/wiki/systems/model-hardware-standard.html.md) and helped build its networking features.
- **One interface.** Agents control different devices from one interface, "with safety limits set for each device". The post still calls it a research preview.
- **From one device to fleets.** Arm's work lets "authorized agents" find and operate many devices across a network, for example robots and cameras from different makers on a factory floor. It also reaches small devices: MHS can run on the chip inside a temperature sensor, with no separate computer in between.
- **Adoption, as the vendors' plans.** Infineon is making its chips compatible, and NXP is exploring it. A maker of collaborative robot arms has let agents program its robots through MHS, "with each robot's own safety limits in place". AWS is adding support to its open-source agent toolkit, and Oracle is exploring it.
- **Next.** Anthropic, Arm and HHMI Janelia are preparing to open-source the standard; no date is given.

## How

An announcement with no specification, code or measurements.

## Limits

A careful reader adds:

- **"Authorized agents" is not explained.** The post does not say who authorizes an agent, for what, or for how long.
- **Limits stay with each device.** The post does not say what enforces them; Arm's own announcement says the devices do ([Arm and Anthropic join forces to connect AI agents to the physical world](https://silentzero.ooo/wiki/sources/2026-arm-anthropic-join-forces.html.md)).
- **Plans, not deployments.** The vendor items are plans and explorations, except the one robot maker's use, which the post reports without detail. The post's general claim that companies in several sectors use MHS names no company and gives no detail.

## Against the wiki

- [Anthropic 2026c: Previewing the Model Hardware Standard](https://silentzero.ooo/wiki/sources/2026-anthropic-model-hardware-standard.html.md): extends it to networks and small devices, and names the partners.
- [Arm and Anthropic join forces to connect AI agents to the physical world](https://silentzero.ooo/wiki/sources/2026-arm-anthropic-join-forces.html.md): the same day's announcement from Arm, which says more about permissions and limits.

## For Silent Zero

Our reading: an MHS endpoint on the chip inside a sensor puts the agent interface on the device itself. This is the kind of small part a Silent Zero system could carry beside its loop. Whether it does is a question for [Model Hardware Standard](https://silentzero.ooo/wiki/systems/model-hardware-standard.html.md). No `design/` page changes state.

## Related pages

- [Model Hardware Standard](https://silentzero.ooo/wiki/systems/model-hardware-standard.html.md)
- [Anthropic 2026c: Previewing the Model Hardware Standard](https://silentzero.ooo/wiki/sources/2026-anthropic-model-hardware-standard.html.md)
- [Arm and Anthropic join forces to connect AI agents to the physical world](https://silentzero.ooo/wiki/sources/2026-arm-anthropic-join-forces.html.md)
