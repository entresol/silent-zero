# Traffic Management Interfaces for the Next Generation (Open-RMF)

> A proposal for Open-RMF’s next traffic interfaces: not limited to one central dispatcher, still a central destination check. design, full text.

Source · Grey 2025 · LLM reviewed · updated 2026-12-25 · https://silentzero.ooo/wiki/sources/2025-grey-traffic-management-interfaces.html

Post by the Discourse user "Grey" (shown as an OSRA TGC member) in the Open Robotics forum, 22 June 2025. [Thread](https://discourse.openrobotics.org/t/traffic-management-interfaces-for-the-next-generation/44414). Read in full: the opening post and its seven replies, the latest of 15 May 2026, as saved on 25 December 2026. The figures were not read. It is a proposal for discussion; nothing in it has been released.

## What it shows

- **Goals.** Interfaces for the traffic management of the "next generation" of Open-RMF that map onto VDA 5050 and the MassRobotics AMR Interop standard, integrate with the Nav2 navigation stack, serve both AGVs and AMRs, and are modular, with commercial-friendly open-source reference implementations. Task management is left to a later post.
- **Four modules.** Dispatching goals to robots; reserving destinations so that goals do not conflict; generating conflict-free multi-agent plans; executing a plan, including doors and lifts. Each is meant to be implementable independently and replaceable per deployment.
- **Two base topics per robot.** `~/destination` says where a robot must go; `~/plan` how it gets there, with traffic it must wait for and actions along the way. Component topics add error and progress reports, which are mandatory, and optionally goals, a declared path, release and a safe zone; each robot prefixes the topics with its own namespace.
- **Decentralised goals, one checker.** "Open-RMF does not want to be limited to a single centralized dispatching architecture". Goals may be dispatched in a decentralised way through `~/destination/goal`, while "a central authority to identify conflicts between goals", the destination server, sends a robot to its goal or to a detour such as a parking spot.
- **Base and horizon taken from VDA 5050.** `~/plan/release` follows VDA 5050's split between the released base and the changeable horizon. The post warns that controlling a traffic-light robot by explicit pause and resume is error prone with latency: paused too late, it can drive into the horizon and cause a physical deadlock; paused too early, it can block another robot. It recommends telling the robot how far it may travel instead.
- **Safe zones for AMRs.** Traffic-aware costmaps give each AMR the space allocated to it, so that its own planner can move freely inside without creating conflicts; space can be taken back and given to other robots, and a blocked target leads the robot to ask for a new plan.
- **Integration with VDA 5050.** The plan executor can act as a VDA 5050 master control for compliant AGVs; an existing master control can be bridged in as a plan server; or it can be read only, in which case "there may be situations where deadlock cannot be avoided".

The replies add a warning that the names `plan` and `path` will collide with Nav2's own topics, with a pointer to Nav2's Route Server, a question on pausing that the author answers by keeping destinations stable once assigned, so that a pause does not cascade into reassignments, and by proposing a `~/delay` topic instead, and a link to a separate proof of concept for delay evidence.

## How

A design proposal with message definitions in a prototyping repository and integration diagrams. It reports no measurement.

## Limits

What the post says: it is meant to "kick off a discussion" and asks for feedback; a follow-up taxonomy of vendor APIs is announced.

A careful reader adds:

- **No results.** The post shows designs and reports no tests.
- **No adversary.** As in the first generation ([Open Robotics (undated): RMF Core Overview, in "Programming Multiple Robots with ROS 2"](https://silentzero.ooo/wiki/sources/nd-osrf-rmf-core-overview.html.md)), participants are assumed to report honestly; nothing addresses a robot or fleet that lies.
- **Author.** The post names its author only by forum name.

## Against the wiki

- [Open Robotics (undated): RMF Core Overview, in "Programming Multiple Robots with ROS 2"](https://silentzero.ooo/wiki/sources/nd-osrf-rmf-core-overview.html.md): **extends**. The next generation is planned as four independently replaceable modules and adds AMR safe zones; it keeps a central checker for conflicts between goals. Our reading: it takes apart what the first generation held in one schedule and one negotiation scheme.
- [VDA 5050 version 2.1.0, the interface between AGVs and a master control](https://silentzero.ooo/wiki/sources/2025-vda-interface-communication-automated.html.md): **confirms** the base-and-horizon pattern, now adopted outside VDA 5050. Our reading: it is becoming shared vocabulary between fleet systems.
- [Real-time loops](https://silentzero.ooo/wiki/design/real-time-loops.html.md): **touches**. Our reading: the warning on pause and resume under latency is the fleet-level form of the point that timing cannot be left to a remote party.
- [ROS and ROS 2](https://silentzero.ooo/wiki/systems/ros.html.md): **extends**. A second-generation multi-fleet layer for ROS 2 under design.
- [Multi-robot coordination](https://silentzero.ooo/wiki/concepts/multi-robot-coordination.html.md): the clearest statement in the sources of a design that allows decentralised dispatching while keeping conflict checking central.

## For Silent Zero

Our reading: the recommendation to send a robot "how far it may travel" rather than a live stop command fits a robot whose local loop holds the last limit it was given and stops there by itself. That property lies in the robot, whatever fleet software sends the limit. [Many robots](https://silentzero.ooo/wiki/design/many-robots.html.md) takes this up. No `design/` page changes state.

## Sources

- [Open Robotics (undated): RMF Core Overview, in "Programming Multiple Robots with ROS 2"](https://silentzero.ooo/wiki/sources/nd-osrf-rmf-core-overview.html.md)
- [VDA 5050 version 2.1.0, the interface between AGVs and a master control](https://silentzero.ooo/wiki/sources/2025-vda-interface-communication-automated.html.md)

## Related pages

- [Many robots](https://silentzero.ooo/wiki/design/many-robots.html.md)
- [Real-time loops](https://silentzero.ooo/wiki/design/real-time-loops.html.md)
- [Multi-robot coordination](https://silentzero.ooo/wiki/concepts/multi-robot-coordination.html.md)
- [ROS and ROS 2](https://silentzero.ooo/wiki/systems/ros.html.md)
