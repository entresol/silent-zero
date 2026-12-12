---
type: system
status: reviewed
sources: [2022-macenski-ros2-design-architecture, 2019-casini-ros2-response-time, 2022-deng-insecurity-secure-ros2, 2020-kolak-ros-ecosystem-village, 2026-osrf-ros-metrics-report, 2024-osrf-osra-faq, 2021-pangercic-apex-ros2-iso26262, 2024-studer-securing-ros-sel4, 2026-lide-arsenal-assured-robotics, 2024-royce-rosa-robot-agent, 2026-cardenas-rosclaw-agentic-control, nd-sysgo-robotics-humanoids]
glossary: ROS 2
updated: 2026-12-11
---

# ROS and ROS 2

The Robot Operating System is, despite its name, not an operating system. Its makers call ROS 2 "a robotics software development kit": client libraries, a middleware for messages between the parts of a robot's software, algorithms and tools, running as processes on Linux, Windows or macOS ([[2022-macenski-ros2-design-architecture]], §III, Table I). A real-time study calls it "a middleware layer and not a proper operating system" ([[2019-casini-ros2-response-time]], §1). ROS 1 was popularised by Willow Garage; ROS 2 is a redesign on DDS, after ROS 1 proved short of security, reliability over lossy links and support for embedded systems ([[2022-macenski-ros2-design-architecture]], §I–II).

## State, December 2026

- **Spread.** The project counts 984 million package downloads in 2025, 1.3 million unique IP addresses in October 2025, ROS 2 at 91.2% of downloads and 34,614 packages through apt ([[2026-osrf-ros-metrics-report]]). These are downloads, not robots in production.
- **Ecosystem.** A few foundational working groups carried ROS 1: they accounted for more than 80% of all dependencies, 82% of ROS packages on GitHub relied only on them, and their membership grew little; only 1.8% of dependencies named a version ([[2020-kolak-ros-ecosystem-village]], data to 2020). The ROS 2 review counts 45 packages at the highest quality level ([[2022-macenski-ros2-design-architecture]], §III-E).
- **Who maintains it.** The OSRF's for-profit arm, whose profits paid for infrastructure and some of its engineers' time on ROS, was sold to Intrinsic at the end of 2022; since 2024 the OSRF governs ROS through the Open Source Robotics Alliance, a paid-membership programme with committees, modelled on the Linux and Eclipse foundations ([[2024-osrf-osra-faq]]).
- **Layers.** Client libraries on `rcl`, a C library; below it `rmw`, a middleware interface with interchangeable implementations, in 2022 all based on [[dds]] ([[2022-macenski-ros2-design-architecture]], §III-D). micro-ROS carries ROS 2 to microcontrollers on RTOSes such as FreeRTOS, Zephyr and NuttX ([[2024-studer-securing-ros-sel4]], slide 21).
- **Timing.** ROS 2's executor is its own non-preemptive scheduler on top of the OS's, with polling points that cause priority inversion; bounding response times took a dedicated analysis under a reservation scheduler ([[2019-casini-ros2-response-time]], §3, §5).
- **Security.** Authentication, encryption and access control through DDS-Security and the SROS2 tools ([[2022-macenski-ros2-design-architecture]], §III-G); model checking found four vulnerabilities in SROS2, which an attacker could use to undo its protection on test robots ([[2022-deng-insecurity-secure-ros2]]).
- **Safety.** The certified ROS 2 that exists is a vendor's fork, cut to 24 packages, ROS 2's and the vendor's own, with static memory and no blocking calls, certified to ISO 26262 ASIL D as a safety element out of context ([[2021-pangercic-apex-ros2-iso26262]]). One vendor of a certified kernel, SYSGO, offers to run a full ROS 2 in an untrusted partition beside the safety functions ([[nd-sysgo-robotics-humanoids]]).
- **On seL4.** Two projects for robotic ground vehicles have ported parts of the stack: micro-ROS and Micro-XRCE-DDS with native seL4 nodes ([[2024-studer-securing-ros-sel4]]), and RTI Connext DDS Micro plus ROS 2 nodes that reach DDS through a proxy in a Linux guest, with the integration under way ([[2026-lide-arsenal-assured-robotics]]). Both name DDS and C++ as the hard parts.
- **Agents.** Language-model agents already act on robots through ROS: NASA JPL's ROSA with blacklists and validation in its own runtime ([[2024-royce-rosa-robot-agent]]), and ROSClaw with a validator hook and an independent e-stop, where models differed up to 4.8 times in how often they proposed forbidden actions ([[2026-cardenas-rosclaw-agentic-control]]).

## Licence and code

ROS 2 is under the Apache 2.0 licence, and most packages use it or a similar licence ([[2022-macenski-ros2-design-architecture]], §III). The code lives in the `ros2` organisation on GitHub ([[2026-osrf-ros-metrics-report]]).

## Related

[[dds]], [[sel4]], [[pikeos]], [[mixed-criticality]], [[safety-path]], [[real-time-loops]], [[broker]], [[safety-certification]].

## Open questions

- Which subset of ROS 2 a zOS demonstration would need: `rcl`, one `rmw` and which packages.
- Whether a middleware other than DDS (the `rmw` layer allows it) is the shorter path to a microkernel.
- How many robots in production run ROS; the sources here count downloads.
