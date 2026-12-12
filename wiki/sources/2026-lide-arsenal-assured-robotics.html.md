# ARSENAL

> ARSENAL, seL4 Summit 2026 talk: ROS 2 on seL4 for Army ground vehicles; native RTI DDS and native ROS 2 nodes via a proxy in a Linux guest, integration under way; security services planned. progress, abstract and slides.

Source · Lide 2026 · LLM reviewed · updated 2026-12-11 · https://silentzero.ooo/wiki/sources/2026-lide-arsenal-assured-robotics.html

David Lide (Trusted Science and Technology). "Assured Robotics Embedded Systems and Applications in Ground Vehicles (ARSENAL)", a talk of 15 minutes at the seL4 Summit 2026, Vancouver, on 2 September 2026, in the track "seL4 In Use". [Session page](https://sel4summit2026.sched.com/event/2Prpd). Read: the abstract and speaker line on the session page, and since 2026-12-11 the slides, titled "Autonomous Vehicles with ROS2 using seL4", released for public distribution ([slides](https://sel4.systems/Summit/2026/slides/assured-robotics.pdf)). No recording was read. Until 2026-12-11 this page rested on the abstract alone and was of kind `report`; the slides report work done, so it is now `progress`.

The talk concerns a project for military ground vehicles, a field the schema asks the team about before a source is worked in. The team decided on 2026-11-19 to work it in with this note. The page states what the talk says and judges neither the use nor the project.

## What it shows

From the abstract:

- **The problem as stated.** ROS, the Robot Operating System, was not designed for the performance and determinism, or the safety and security, that critical missions require. The Robotic Technology Kernel is a ROS-based autonomy library for Army platforms. The abstract says its stack of RTK over ROS over Linux carries Linux's large resource overhead and attack surface, so that an attacker may use a known Ubuntu vulnerability to gain a footing on a vehicle.
- **The plan.** ARSENAL is to give a modular, open ROS 2 stack on military embedded platforms, with seL4 as a separation kernel. Two configurations: Option 1 keeps the usual ROS 2 with DDS, the data distribution service, on a minimized Linux kernel on seL4; Option 2 runs DDS and ROS 2 on seL4, to run mission applications with minimal platform resource requirements. The abstract names teleoperation, autonomy and swarm use cases.
- **Planned services.** Memory separation and process isolation, a data-flow monitor, intrusion detection and policy enforcement, and encryption of data exchanged between applications and between platforms, with TLS on the open transport layer. The abstract introduces them as capabilities the effort will have and says ARSENAL "will provide unprecedented, holistic security and resilience".
- **State, by the abstract.** The authors have analysed the design and made decisions, and have built a proof of concept for each option. Four thrusts remain: integrating DDS and ROS 2 on seL4, security capabilities, a move of the tooling from CAmkES to Microkit, and a capability demonstration.

From the slides:

- **Two paths.** Porting RTI Connext DDS and porting ROS 2 to seL4 each proved "quite challenging and time-consuming", so the team split the work (slide 4). Bottom-up: RTI Connext DDS Micro in a CAmkES component on seL4, with the picoTCP network stack built into the component and a virtual Ethernet link to the Linux guest's driver, exchanging a test topic with an external PC (slides 6 and 7). Timers, threads and semaphores came from CAmkES (a 10 ms tick from its time server, pools of threads and semaphores declared in the assembly); a separate TCP/IP server component was dropped for performance (slide 8). Top-down: ROS 2 nodes run in a seL4 component and reach DDS through a micro-ROS proxy in the Linux guest; ROS 2's tools in the guest see the native nodes (slides 9 to 13).
- **State.** Both paths reached their goal; their integration is "Work in Progress". A C layer between ROS 2 and RTI DDS has to be written, and an initial integration lets a native seL4 ROS 2 node use full RTI Connext DDS (slides 14 and 15). Still to do: C++ ROS 2 applications ("C++ stdlib !!!"), upgrades from ROS 2 Foxy to Humble and of CAmkES, seL4, the guest and RTI DDS, and the security design (slide 15).

## How

A conference abstract and slides with screenshots of nodes exchanging messages. No measurements, latencies or proofs are reported.

## Limits

A careful reader adds:

- **Plans, not results, for security.** The security services are planned; the slides list their design as work still to do (slide 15).
- **No timing figure.** The abstract names latency as an example of mission requirements; neither abstract nor slides report deadlines or determinism achieved.
- **Which kernel.** Neither says which seL4 configuration, whether MCS, beyond an industrial PC.
- **Still leans on Linux.** The native DDS component uses the guest's Ethernet driver, and the native ROS 2 nodes reach full DDS through a proxy in the guest (slides 6, 9).

## Against the wiki

- [seL4](https://silentzero.ooo/wiki/systems/sel4.html.md): an example of seL4 as a separation kernel under a robot stack; the abstract names a later move from CAmkES to [Microkit](https://silentzero.ooo/wiki/systems/microkit.html.md).
- [securing ROS systems with seL4](https://silentzero.ooo/wiki/sources/2024-studer-securing-ros-sel4.html.md): an earlier, independent port of micro-ROS and XRCE-DDS to seL4, with the same gaps (DDS, C++).
- [ROS and ROS 2](https://silentzero.ooo/wiki/systems/ros.html.md), [DDS](https://silentzero.ooo/wiki/systems/dds.html.md): what running ROS 2 on seL4 has required so far.
- [Real-time loops](https://silentzero.ooo/wiki/design/real-time-loops.html.md): no change.

## For Silent Zero

Sections 2.4 and 5 of the paper: "a project for US Army unmanned ground vehicles has built proofs of concept that run ROS 2, the common robot middleware, on seL4 (Lide 2026)", and the table row "ROS 2 on seL4: proofs of concept for Army ground vehicles". Confirmed by the abstract, which reports a proof of concept for each of the two configurations, and, for the native path, more concretely by the slides: a native DDS and native ROS 2 nodes on seL4 were each shown, the latter through a proxy in a Linux guest, and their integration is under way. Our reading: "run ROS 2 on seL4" holds for C nodes with help from the guest, not yet for a full ROS 2 stack alone on seL4. The abstract speaks of the Army and of DoD use cases, so "US" is the paper's wording. Section 6 cites the talk, with seL4's helicopter test, for ROS 2 on seL4 "being developed for US Army ground vehicles", which abstract and slides support. Neither names weapons. No `design/` page changes state.

## Related pages

- [Real-time loops](https://silentzero.ooo/wiki/design/real-time-loops.html.md)
- [DDS](https://silentzero.ooo/wiki/systems/dds.html.md)
- [Microkit](https://silentzero.ooo/wiki/systems/microkit.html.md)
- [ROS and ROS 2](https://silentzero.ooo/wiki/systems/ros.html.md)
- [seL4](https://silentzero.ooo/wiki/systems/sel4.html.md)
- [securing ROS systems with seL4](https://silentzero.ooo/wiki/sources/2024-studer-securing-ros-sel4.html.md)
