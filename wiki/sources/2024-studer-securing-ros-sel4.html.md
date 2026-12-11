# securing ROS systems with seL4

> SeL4 under a robotic vehicle’s ROS software in Linux VMs, then micro-ROS and XRCE-DDS ported and ROS nodes moved to native seL4 threads. progress, slides only.

Source · Studer et al. 2024 · Draft · updated 2026-12-11 · https://silentzero.ooo/wiki/sources/2024-studer-securing-ros-sel4.html

Nathan Studer and Alex Pavey (DornerWorks), Dariusz Mikulski, Yale Empie and Cristian Balas (GVSC, the US Army's ground vehicle centre). "Securing ROS Systems with seL4", seL4 Summit 2024. Read: the 33 slides, released for public distribution. No paper or recording was read; the slides carry no figures.

Like [ARSENAL](https://silentzero.ooo/wiki/sources/2026-lide-arsenal-assured-robotics.html.md), the work concerns military ground vehicles. The page applies the team's decision of 2026-11-19 on that talk: it states what the slides say and judges neither the use nor the project.

## What it shows

- **The starting point.** A robotic vehicle on x86 runs a ROS 2 application, safety functions and network links in one system (slides 7 and 8). Its security requirements include detecting intrusion and invalid sensor data, preventing unauthorised updates and network access, isolating the radio, and returning home on compromise (slide 9).
- **Round one, a "cyber retrofit".** seL4 under the existing software, which runs in Linux virtual machines; seL4 firewalls the radio, monitors network traffic and hides unused I/O (slide 10). The team added drivers, large-memory VMs, VirtIO networking and virtualised MSI interrupts to seL4's tooling (slide 11). It was demonstrated on the vehicle, and a red team was "unsuccessful" (slide 13).
- **What remained.** Direct access to the CAN bus, and critical functions (safety lights, vehicle control) still running in the VM beside the less trusted autonomy stack (slide 14). The goal architecture isolates the CAN bus and runs safety lights and vehicle control independently (slide 15).
- **Round two, ROS on seL4 itself.** The slides compare the two: seL4 is a static, componentised microkernel without a public DDS library and with limited C++ support; ROS expects Linux, is mostly C++ and needs DDS (slide 20). The team ported eProsima's Micro-XRCE-DDS and micro-ROS to seL4 and moved several ROS nodes (joystick input, pose computation, logging, teleoperation) from the VM to native seL4 threads (slides 19, 25).
- **Gaps named.** DDS security, a richer filesystem, the C++ standard library, a POSIX-like thread API and robot-specific drivers (slide 28). Future work lists a conversion to Microkit and its driver framework, verified user-space components, and ARM (slide 29).

## How

An engineering project on a vehicle and a simulator, presented as slides. The DDS candidates were compared by language, threading, transport, RTOS support and security (slide 22); RTI Connext DDS is named as ported to seL4 but closed and restrictively licensed (slide 23).

## Limits

The authors' conclusion: "basic ROS nodes" run as seL4 threads, and "more work is needed" (slide 30). A careful reader adds:

- **Slides only.** No measurements, no description of the red team's scope, and no statement of which seL4 configuration or hardware was used.
- **micro-ROS, not ROS 2.** The native nodes use the microcontroller variant over XRCE-DDS, which needs an agent elsewhere for full DDS; slide 29 lists "Micro-ROS to ROS2" as future work.
- **The VM stays.** In round one, the safety functions still share a VM with the autonomy stack; the slides say so themselves.

## Against the wiki

- [seL4](https://silentzero.ooo/wiki/systems/sel4.html.md): an earlier, independent effort of the kind the 2026 ARSENAL talk reports, two years before it; it extends the "In use" section.
- [ARSENAL](https://silentzero.ooo/wiki/sources/2026-lide-arsenal-assured-robotics.html.md): the same problem, solved with RTI Connext DDS Micro in a CAmkES component and a micro-ROS proxy in the Linux guest.
- [ROS and ROS 2](https://silentzero.ooo/wiki/systems/ros.html.md), [DDS](https://silentzero.ooo/wiki/systems/dds.html.md): what porting ROS 2 to a microkernel requires.

## For Silent Zero

Our reading: two teams independently found the same two-step path, first seL4 under Linux VMs that run ROS, then ROS nodes moved one by one onto seL4, and both stopped at the middleware: DDS and C++. For Silent Zero this marks where a ROS showcase would spend its effort. It also shows the trap the slides name: safety functions left in the VM beside the autonomy stack. [The safety path](https://silentzero.ooo/wiki/design/safety-path.html.md) is supported; no state changes.

## Related pages

- [The safety path](https://silentzero.ooo/wiki/design/safety-path.html.md)
- [DDS](https://silentzero.ooo/wiki/systems/dds.html.md)
- [ROS and ROS 2](https://silentzero.ooo/wiki/systems/ros.html.md)
- [seL4](https://silentzero.ooo/wiki/systems/sel4.html.md)
- [ARSENAL](https://silentzero.ooo/wiki/sources/2026-lide-arsenal-assured-robotics.html.md)
