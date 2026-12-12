---
type: system
status: reviewed
sources: [2022-macenski-ros2-design-architecture, 2022-deng-insecurity-secure-ros2, 2024-studer-securing-ros-sel4, 2026-lide-arsenal-assured-robotics]
short: Standard publish-subscribe middleware under ROS 2
updated: 2026-12-11
---

# DDS

The Data Distribution Service, a standard of the Object Management Group for publish-subscribe communication in distributed systems ([[2024-studer-securing-ros-sel4]], slide 5). ROS 2 chose it for its UDP transport, distributed discovery and a built-in security standard, and the ROS 2 design review says it is used in military, spacecraft and financial systems ([[2022-macenski-ros2-design-architecture]], §I). Quality-of-service settings decide reliability, durability and history per connection (§III-F).

## State, December 2026

- **In ROS 2.** Every `rmw` implementation the ROS 2 review counts as supported is based on DDS; vendors include eProsima (Fast DDS), Eclipse (Cyclone DDS) and RTI (Connext) ([[2022-macenski-ros2-design-architecture]], §III-D; [[2024-studer-securing-ros-sel4]], slides 22–23).
- **Security.** DDS-Security provides authentication, access control and encryption; ROS 2 configures it through SROS2, in which four vulnerabilities were found in 2022, two of them bypassing its access control ([[2022-deng-insecurity-secure-ros2]]).
- **On seL4.** A 2024 project ported eProsima's Micro-XRCE-DDS, a client-agent variant for small devices; it found no public DDS library for seL4 and names DDS security as a gap ([[2024-studer-securing-ros-sel4]]). A 2026 project runs RTI Connext DDS Micro natively in a CAmkES component, with the network driver in a Linux guest ([[2026-lide-arsenal-assured-robotics]]). The 2024 slides call RTI Connext's licence "restrictive, expensive".

## Licence and code

A standard, not a single codebase, with open and commercial implementations. The 2024 slides mark RTI Connext DDS and Twin Oaks CoreDX DDS as not open source and needing a licence ([[2024-studer-securing-ros-sel4]], slide 23).

## Related

[[ros]], [[sel4]].

## Open questions

- Whether a DDS small enough for a protection domain can keep DDS-Security.
