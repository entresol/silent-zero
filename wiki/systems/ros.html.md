# ROS and ROS 2

> ROS and ROS 2: an SDK and middleware on a host OS, not an operating system; downloads, ecosystem, governance since the sale of the OSRF’s for-profit arm, its executor’s timing, broken SROS2, a certified fork of 24 packages, partial ports to seL4, LLM agents acting through it.

System · LLM reviewed · updated 2026-12-11 · 12 sources · https://silentzero.ooo/wiki/systems/ros.html

The Robot Operating System is, despite its name, not an operating system. Its makers call ROS 2 "a robotics software development kit": client libraries, a middleware for messages between the parts of a robot's software, algorithms and tools, running as processes on Linux, Windows or macOS ([ROS 2, design and uses in the wild](https://silentzero.ooo/wiki/sources/2022-macenski-ros2-design-architecture.html.md), §III, Table I). A real-time study calls it "a middleware layer and not a proper operating system" ([response times of ROS 2 processing chains](https://silentzero.ooo/wiki/sources/2019-casini-ros2-response-time.html.md), §1). ROS 1 was popularised by Willow Garage; ROS 2 is a redesign on DDS, after ROS 1 proved short of security, reliability over lossy links and support for embedded systems ([ROS 2, design and uses in the wild](https://silentzero.ooo/wiki/sources/2022-macenski-ros2-design-architecture.html.md), §I–II).

## State, December 2026

- **Spread.** The project counts 984 million package downloads in 2025, 1.3 million unique IP addresses in October 2025, ROS 2 at 91.2% of downloads and 34,614 packages through apt ([the 2025 ROS metrics report](https://silentzero.ooo/wiki/sources/2026-osrf-ros-metrics-report.html.md)). These are downloads, not robots in production.
- **Ecosystem.** A few foundational working groups carried ROS 1: they accounted for more than 80% of all dependencies, 82% of ROS packages on GitHub relied only on them, and their membership grew little; only 1.8% of dependencies named a version ([the ROS ecosystem](https://silentzero.ooo/wiki/sources/2020-kolak-ros-ecosystem-village.html.md), data to 2020). The ROS 2 review counts 45 packages at the highest quality level ([ROS 2, design and uses in the wild](https://silentzero.ooo/wiki/sources/2022-macenski-ros2-design-architecture.html.md), §III-E).
- **Who maintains it.** The OSRF's for-profit arm, whose profits paid for infrastructure and some of its engineers' time on ROS, was sold to Intrinsic at the end of 2022; since 2024 the OSRF governs ROS through the Open Source Robotics Alliance, a paid-membership programme with committees, modelled on the Linux and Eclipse foundations ([the Open Source Robotics Alliance FAQ](https://silentzero.ooo/wiki/sources/2024-osrf-osra-faq.html.md)).
- **Layers.** Client libraries on `rcl`, a C library; below it `rmw`, a middleware interface with interchangeable implementations, in 2022 all based on [DDS](https://silentzero.ooo/wiki/systems/dds.html.md) ([ROS 2, design and uses in the wild](https://silentzero.ooo/wiki/sources/2022-macenski-ros2-design-architecture.html.md), §III-D). micro-ROS carries ROS 2 to microcontrollers on RTOSes such as FreeRTOS, Zephyr and NuttX ([securing ROS systems with seL4](https://silentzero.ooo/wiki/sources/2024-studer-securing-ros-sel4.html.md), slide 21).
- **Timing.** ROS 2's executor is its own non-preemptive scheduler on top of the OS's, with polling points that cause priority inversion; bounding response times took a dedicated analysis under a reservation scheduler ([response times of ROS 2 processing chains](https://silentzero.ooo/wiki/sources/2019-casini-ros2-response-time.html.md), §3, §5).
- **Security.** Authentication, encryption and access control through DDS-Security and the SROS2 tools ([ROS 2, design and uses in the wild](https://silentzero.ooo/wiki/sources/2022-macenski-ros2-design-architecture.html.md), §III-G); model checking found four vulnerabilities in SROS2, which an attacker could use to undo its protection on test robots ([the (in)security of Secure ROS 2](https://silentzero.ooo/wiki/sources/2022-deng-insecurity-secure-ros2.html.md)).
- **Safety.** The certified ROS 2 that exists is a vendor's fork, cut to 24 packages, ROS 2's and the vendor's own, with static memory and no blocking calls, certified to ISO 26262 ASIL D as a safety element out of context ([how Apex.AI certified ROS 2](https://silentzero.ooo/wiki/sources/2021-pangercic-apex-ros2-iso26262.html.md)). One vendor of a certified kernel, SYSGO, offers to run a full ROS 2 in an untrusted partition beside the safety functions ([SYSGO: PikeOS for robotics and humanoids](https://silentzero.ooo/wiki/sources/nd-sysgo-robotics-humanoids.html.md)).
- **On seL4.** Two projects for robotic ground vehicles have ported parts of the stack: micro-ROS and Micro-XRCE-DDS with native seL4 nodes ([securing ROS systems with seL4](https://silentzero.ooo/wiki/sources/2024-studer-securing-ros-sel4.html.md)), and RTI Connext DDS Micro plus ROS 2 nodes that reach DDS through a proxy in a Linux guest, with the integration under way ([ARSENAL](https://silentzero.ooo/wiki/sources/2026-lide-arsenal-assured-robotics.html.md)). Both name DDS and C++ as the hard parts.
- **Agents.** Language-model agents already act on robots through ROS: NASA JPL's ROSA with blacklists and validation in its own runtime ([ROSA, the Robot Operating System Agent](https://silentzero.ooo/wiki/sources/2024-royce-rosa-robot-agent.html.md)), and ROSClaw with a validator hook and an independent e-stop, where models differed up to 4.8 times in how often they proposed forbidden actions ([ROSClaw](https://silentzero.ooo/wiki/sources/2026-cardenas-rosclaw-agentic-control.html.md)).

## Licence and code

ROS 2 is under the Apache 2.0 licence, and most packages use it or a similar licence ([ROS 2, design and uses in the wild](https://silentzero.ooo/wiki/sources/2022-macenski-ros2-design-architecture.html.md), §III). The code lives in the `ros2` organisation on GitHub ([the 2025 ROS metrics report](https://silentzero.ooo/wiki/sources/2026-osrf-ros-metrics-report.html.md)).

## Related

[DDS](https://silentzero.ooo/wiki/systems/dds.html.md), [seL4](https://silentzero.ooo/wiki/systems/sel4.html.md), [PikeOS](https://silentzero.ooo/wiki/systems/pikeos.html.md), [Mixed criticality](https://silentzero.ooo/wiki/concepts/mixed-criticality.html.md), [The safety path](https://silentzero.ooo/wiki/design/safety-path.html.md), [Real-time loops](https://silentzero.ooo/wiki/design/real-time-loops.html.md), [The broker](https://silentzero.ooo/wiki/design/broker.html.md), [Safety certification](https://silentzero.ooo/wiki/concepts/safety-certification.html.md).

## Open questions

- Which subset of ROS 2 a Silent Zero demonstration would need: `rcl`, one `rmw` and which packages.
- Whether a middleware other than DDS (the `rmw` layer allows it) is the shorter path to a microkernel.
- How many robots in production run ROS; the sources here count downloads.

## Sources

- [ARSENAL](https://silentzero.ooo/wiki/sources/2026-lide-arsenal-assured-robotics.html.md)
- [how Apex.AI certified ROS 2](https://silentzero.ooo/wiki/sources/2021-pangercic-apex-ros2-iso26262.html.md)
- [response times of ROS 2 processing chains](https://silentzero.ooo/wiki/sources/2019-casini-ros2-response-time.html.md)
- [ROS 2, design and uses in the wild](https://silentzero.ooo/wiki/sources/2022-macenski-ros2-design-architecture.html.md)
- [ROSA, the Robot Operating System Agent](https://silentzero.ooo/wiki/sources/2024-royce-rosa-robot-agent.html.md)
- [ROSClaw](https://silentzero.ooo/wiki/sources/2026-cardenas-rosclaw-agentic-control.html.md)
- [securing ROS systems with seL4](https://silentzero.ooo/wiki/sources/2024-studer-securing-ros-sel4.html.md)
- [SYSGO: PikeOS for robotics and humanoids](https://silentzero.ooo/wiki/sources/nd-sysgo-robotics-humanoids.html.md)
- [the (in)security of Secure ROS 2](https://silentzero.ooo/wiki/sources/2022-deng-insecurity-secure-ros2.html.md)
- [the 2025 ROS metrics report](https://silentzero.ooo/wiki/sources/2026-osrf-ros-metrics-report.html.md)
- [the Open Source Robotics Alliance FAQ](https://silentzero.ooo/wiki/sources/2024-osrf-osra-faq.html.md)
- [the ROS ecosystem](https://silentzero.ooo/wiki/sources/2020-kolak-ros-ecosystem-village.html.md)

## Related pages

- [Real-time loops](https://silentzero.ooo/wiki/design/real-time-loops.html.md)
- [The broker](https://silentzero.ooo/wiki/design/broker.html.md)
- [The safety path](https://silentzero.ooo/wiki/design/safety-path.html.md)
- [Mixed criticality](https://silentzero.ooo/wiki/concepts/mixed-criticality.html.md)
- [Multi-robot coordination](https://silentzero.ooo/wiki/concepts/multi-robot-coordination.html.md)
- [Reference monitor](https://silentzero.ooo/wiki/concepts/reference-monitor.html.md)
- [Safety certification](https://silentzero.ooo/wiki/concepts/safety-certification.html.md)
- [Time-Sensitive Networking (TSN)](https://silentzero.ooo/wiki/concepts/time-sensitive-networking.html.md)
- [DDS](https://silentzero.ooo/wiki/systems/dds.html.md)
- [Model Hardware Standard](https://silentzero.ooo/wiki/systems/model-hardware-standard.html.md)
- [PikeOS](https://silentzero.ooo/wiki/systems/pikeos.html.md)
- [seL4](https://silentzero.ooo/wiki/systems/sel4.html.md)
- [Open Robotics (undated): RMF Core Overview, in "Programming Multiple Robots with ROS 2"](https://silentzero.ooo/wiki/sources/nd-osrf-rmf-core-overview.html.md)
- [Time-Sensitive Networking for robotics](https://silentzero.ooo/wiki/sources/2018-gutierrez-time-sensitive-networking.html.md)
- [Traffic Management Interfaces for the Next Generation (Open-RMF)](https://silentzero.ooo/wiki/sources/2025-grey-traffic-management-interfaces.html.md)
- [VDA 5050 version 2.1.0, the interface between AGVs and a master control](https://silentzero.ooo/wiki/sources/2025-vda-interface-communication-automated.html.md)
- [VDA 5050 version 3.0.1, the interface between mobile robots and a fleet control](https://silentzero.ooo/wiki/sources/2026-vda-interface-communication-mobile.html.md)
