---
type: source
id: nd-ieee-time-sensitive-networking
status: reviewed
read: full
kind: report
sources: [nd-ieee-time-sensitive-networking]
updated: 2026-12-25
---

# IEEE 802.1: the Time-Sensitive Networking Task Group

The page of the TSN Task Group of the IEEE 802.1 Working Group, undated, read from a copy saved on 25 December 2026 (its sidebar then listed agendas for the January 2027 interim session). [Page](https://1.ieee802.org/tsn/). The page's own text was read in full; the standards it lists are sold by the IEEE and were not read.

## What it shows

- **The charter.** The group is to provide "deterministic connectivity" through IEEE 802 networks, which the page defines as guaranteed packet transport with bounded latency, low packet delay variation and low packet loss. It grew out of the Audio Video Bridging (AVB) group, and the TSN standards include the AVB ones.
- **Base standards.** The page lists six, among them 802.1Q-2022 (bridges and bridged networks), 802.1AS-2025 (timing and synchronisation for time-sensitive applications) and 802.1CB-2017 (frame replication and elimination for reliability).
- **Where the mechanisms of the robot literature sit.** The time-aware shaper is 802.1Qbv-2015, "Enhancements for Scheduled Traffic", and frame preemption is 802.1Qbu-2016; both amended 802.1Q-2014 and have been rolled into 802.1Q-2018. Per-stream filtering and policing (802.1Qci), cyclic queuing and forwarding (802.1Qch) and asynchronous traffic shaping (802.1Qcr-2020) are further amendments of 802.1Q.
- **Time synchronisation.** The page describes 802.1AS-2011 as a layer-2 time service made with the IEEE 1588 working group, whose point-to-point Ethernet part is a profile of IEEE 1588-2008; it has been revised in 2020 and 2025. Amendments of 2024 add hot standby and clock drift error reduction (802.1ASdm), and one of 2026 adds "Fault-Tolerant Timing with Time Integrity" (802.1ASed).
- **Profiles.** The page lists published profiles for audio and video (802.1BA), fronthaul (802.1CM), automotive in-vehicle Ethernet (802.1DG-2025) and aerospace onboard Ethernet (802.1DP-2025 / SAE AS 6675); the industrial automation profile IEC/IEEE 60802 is listed beside them, without a year.
- **Open work.** Among the projects in progress is P802.1Qee, "Traffic Engineering for Bridged Networks that include Wireless Technologies", and P802.1DU on cut-through forwarding.
- **Access.** Published standards can be bought from the IEEE and become free through its Get Program six months after publication; drafts are open only to working-group participants. Meetings are open to all.

## How

A standards body describes its own work, with a charter, a list of standards and projects, and meeting rules. It contains no technical description of any mechanism and no measurement.

## Limits

A careful reader adds:

- **A list, no content.** What the shaper or 802.1AS guarantee, and under which assumptions, is in the standards, which the wiki has not read. The descriptions of the shaper and of clock synchronisation on other pages come from [[2018-gutierrez-time-sensitive-networking]] and [[2026-rodriguez-martin-impact-5g-latency]].
- **Undated.** The page carries no date of its own; the state described is that of the copy of 25 December 2026.
- **Wireless is open work.** The only wireless item is a project, P802.1Qee, not a published standard. Our reading: on the page's own terms, bounded latency over wireless links is not yet standardised by this group.
- **No security property.** The group's security work (MACsec, device identity) is a separate task group on the same site; the page claims nothing about authenticated time. The 2026 amendment on "time integrity" is named by title only.

## Against the wiki

- [[time-sensitive-networking]]: source for the page, for names, numbers and the state of the standards.
- [[drivers]]: **touches**. The standards place scheduling and time stamping in bridges and network interfaces; a zOS network driver on such hardware would have to configure them. No page of the wiki covers that yet.
- [[dds]]: no direct relation; the page names no middleware.

## For zOS

- [[real-time-loops]]: no change of state. Our reading: the charter's "bounded latency" is a property of a configured network, of switches and clocks; a zOS loop that depends on a message from another machine can use such a bound only as an assumption about that network.
- [[many-robots]]: the page shows that clock synchronisation for bridged networks is standardised and revised (2011, 2020, 2025) and that fault tolerance of timing was added in 2026. Our reading: a group of robots that coordinates in time would use such a service from the network; it does not need to come from the kernel.
