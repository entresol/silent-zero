# DDS

> The OMG’s publish-subscribe standard under ROS 2; DDS-Security; two partial ports to seL4.

System · LLM reviewed · updated 2026-12-11 · 4 sources · https://silentzero.ooo/wiki/systems/dds.html

The Data Distribution Service, a standard of the Object Management Group for publish-subscribe communication in distributed systems ([securing ROS systems with seL4](https://silentzero.ooo/wiki/sources/2024-studer-securing-ros-sel4.html.md), slide 5). ROS 2 chose it for its UDP transport, distributed discovery and a built-in security standard, and the ROS 2 design review says it is used in military, spacecraft and financial systems ([ROS 2, design and uses in the wild](https://silentzero.ooo/wiki/sources/2022-macenski-ros2-design-architecture.html.md), §I). Quality-of-service settings decide reliability, durability and history per connection (§III-F).

## State, December 2026

- **In ROS 2.** Every `rmw` implementation the ROS 2 review counts as supported is based on DDS; vendors include eProsima (Fast DDS), Eclipse (Cyclone DDS) and RTI (Connext) ([ROS 2, design and uses in the wild](https://silentzero.ooo/wiki/sources/2022-macenski-ros2-design-architecture.html.md), §III-D; [securing ROS systems with seL4](https://silentzero.ooo/wiki/sources/2024-studer-securing-ros-sel4.html.md), slides 22–23).
- **Security.** DDS-Security provides authentication, access control and encryption; ROS 2 configures it through SROS2, in which four vulnerabilities were found in 2022, two of them bypassing its access control ([the (in)security of Secure ROS 2](https://silentzero.ooo/wiki/sources/2022-deng-insecurity-secure-ros2.html.md)).
- **On seL4.** A 2024 project ported eProsima's Micro-XRCE-DDS, a client-agent variant for small devices; it found no public DDS library for seL4 and names DDS security as a gap ([securing ROS systems with seL4](https://silentzero.ooo/wiki/sources/2024-studer-securing-ros-sel4.html.md)). A 2026 project runs RTI Connext DDS Micro natively in a CAmkES component, with the network driver in a Linux guest ([ARSENAL](https://silentzero.ooo/wiki/sources/2026-lide-arsenal-assured-robotics.html.md)). The 2024 slides call RTI Connext's licence "restrictive, expensive".

## Licence and code

A standard, not a single codebase, with open and commercial implementations. The 2024 slides mark RTI Connext DDS and Twin Oaks CoreDX DDS as not open source and needing a licence ([securing ROS systems with seL4](https://silentzero.ooo/wiki/sources/2024-studer-securing-ros-sel4.html.md), slide 23).

## Related

[ROS and ROS 2](https://silentzero.ooo/wiki/systems/ros.html.md), [seL4](https://silentzero.ooo/wiki/systems/sel4.html.md).

## Open questions

- Whether a DDS small enough for a protection domain can keep DDS-Security.

## Sources

- [ARSENAL](https://silentzero.ooo/wiki/sources/2026-lide-arsenal-assured-robotics.html.md)
- [ROS 2, design and uses in the wild](https://silentzero.ooo/wiki/sources/2022-macenski-ros2-design-architecture.html.md)
- [securing ROS systems with seL4](https://silentzero.ooo/wiki/sources/2024-studer-securing-ros-sel4.html.md)
- [the (in)security of Secure ROS 2](https://silentzero.ooo/wiki/sources/2022-deng-insecurity-secure-ros2.html.md)

## Related pages

- [Multi-robot coordination](https://silentzero.ooo/wiki/concepts/multi-robot-coordination.html.md)
- [Time-Sensitive Networking (TSN)](https://silentzero.ooo/wiki/concepts/time-sensitive-networking.html.md)
- [ROS and ROS 2](https://silentzero.ooo/wiki/systems/ros.html.md)
- [seL4](https://silentzero.ooo/wiki/systems/sel4.html.md)
- [IEEE 802.1: the Time-Sensitive Networking Task Group](https://silentzero.ooo/wiki/sources/nd-ieee-time-sensitive-networking.html.md)
- [Time-Sensitive Networking for robotics](https://silentzero.ooo/wiki/sources/2018-gutierrez-time-sensitive-networking.html.md)
- [VDA 5050 version 2.1.0, the interface between AGVs and a master control](https://silentzero.ooo/wiki/sources/2025-vda-interface-communication-automated.html.md)
- [VDA 5050 version 3.0.1, the interface between mobile robots and a fleet control](https://silentzero.ooo/wiki/sources/2026-vda-interface-communication-mobile.html.md)
