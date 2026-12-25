# Time-Sensitive Networking for robotics

> TSN for robots, measured over two hops: the time-aware shaper keeps the spread at or below 0.56 µs. measurement, full text.

Source · Gutiérrez et al. 2018 · LLM reviewed · updated 2026-12-25 · https://silentzero.ooo/wiki/sources/2018-gutierrez-time-sensitive-networking.html

Carlos San Vicente Gutiérrez, Lander Usategui San Juan, Irati Zamalloa Ugarte and Víctor Mayoral Vilches (Erle Robotics). Preprint, arXiv 1804.07643, version 2 of 11 September 2018; no venue is named. [arXiv](https://arxiv.org/abs/1804.07643).

## What it shows

- **Why switched Ethernet is not deterministic.** In the authors' timing model every term of the end-to-end delay is fixed except the queuing delay in each switch, which depends on how full the queue is when a frame arrives (§III-B, Eq. 3). Priorities alone do not remove it. A high-priority frame still waits for a lower-priority frame already on the wire, and frames of the same priority contend with each other (§III-A).
- **What the time-aware shaper does.** IEEE 802.1Qbv divides a cycle into time slots per traffic class and opens or closes a gate for each queue, with a guard band before every time-critical slot so that the link is free when the scheduled frame arrives. The gates need synchronised clocks on every device; the paper names IEEE 1588 PTP as the most used protocol and 802.1AS, a profile of it, as requiring sub-microsecond synchronisation among capable devices (§III-A). Frame preemption (802.1Qbu) alone does not guarantee a deterministic latency, because a preemptable fragment can be up to 124 bytes in the worst case (§III-A).
- **Measured, same priority.** With all flows in the best-effort queue and a 90 Mbit/s background stream on a 100 Mbit/s link, the actuator one hop away saw a worst case of 2,804 µs and the one two hops away 22,822 µs, against about 10 µs without load (Table II). The authors call the latency unbounded and report higher delays and even packet loss when the background load rises or the actuator's send rate falls (§IV, Experiment 1).
- **Measured, strict priority.** In the highest-priority queue the worst case under load was 127.22 µs at one hop and 253.33 µs at two hops at 100 Mbit/s, close to the 120 µs per switch that one 1,500-byte frame takes to transmit; at 1 Gbit/s it was 13.48 and 27.16 µs (Tables II and III). The delay adds up per bridge (§IV, Experiment 2).
- **Measured, time-aware shaper.** With the shaper configured on both bridged endpoints, the spread between minimum and maximum delay was at most 0.56 µs in every case, with and without background load, for example 0.27 µs and 0.34 µs at 1 Gbit/s under 900 Mbit/s of load (Tables II and III; §IV, Experiment 3). The authors call this sub-microsecond jitter.
- **What the authors expect.** TSN will become "the de facto standard" for layers 1 and 2 in robotics, and many existing real-time industrial solutions will slowly be replaced by it (Abstract, §V). For the higher layers they foresee "a contending landscape" in which middleware such as OPC UA and DDS integrates TSN, and they note that vendors of both are working on it (§II, §V). This is a forecast; the experiments do not test it.

## How

A modular robot arm reduced to its network. Two TSN-capable bridged endpoints stand in for two actuators in a chain, and two PCs with Intel i210 cards stand in for a high-bandwidth sensor at the end of the chain and the robot controller. Each actuator sends 256-byte UDP packets every millisecond; iperf adds 1,500-byte background traffic at 90 per cent of link capacity. Delays were taken from the i210's hardware time stamps at the controller, 10,000 samples over 10 seconds per case, with the switches in cut-through mode (§IV). The make of the bridged endpoints is not named.

## Limits

The authors say themselves that Experiment 1 does not analyse the switch's arbitration policy; it only illustrates the effect of same-priority blocking (§IV).

A careful reader adds:

- **Small and short.** Two hops, three senders, ten seconds per case. A worst case seen in 10,000 samples is an observation, and the paper derives no bound for the scheduled case.
- **The schedule was set by hand.** The transmit times were configured on the endpoints; how a schedule is computed for a larger network, or changed when a device joins, is not covered.
- **Wired, one network.** The setup has one synchronised Ethernet segment; the paper does not measure the clock synchronisation itself, only its effect through the shaper.
- **The forecast is the authors'.** References 1 to 3 are the authors' own earlier papers on interoperable robot components. The paper's main claim about the future of robot networking rests on argument; the measurements do not address it.

## Against the wiki

- [DDS](https://silentzero.ooo/wiki/systems/dds.html.md): **extends**. The page describes DDS as ROS 2's middleware. This paper places DDS above TSN and reports that DDS and OPC UA vendors are working to integrate TSN; it gives no measurement of DDS over TSN.
- [ROS and ROS 2](https://silentzero.ooo/wiki/systems/ros.html.md): **extends**, by the same point. It reports nothing about ROS's own timing.
- [Real-time loops](https://silentzero.ooo/wiki/design/real-time-loops.html.md): **extends**. Every measurement on that page concerns one machine. This paper is the wiki's first measurement of the network between a controller and its actuators, and shows that the network adds a delay that is bounded only when every switch follows a shared schedule.
- [Drivers](https://silentzero.ooo/wiki/design/drivers.html.md): **touches**. The time-aware shaper and hardware time stamps sit in the network interface and switch; an Ethernet driver for such hardware would have to configure them. The page's Ethernet driver proof does not cover that.
- [Time-Sensitive Networking (TSN)](https://silentzero.ooo/wiki/concepts/time-sensitive-networking.html.md), [Multi-robot coordination](https://silentzero.ooo/wiki/concepts/multi-robot-coordination.html.md): source for both pages.

## For Silent Zero

- [Real-time loops](https://silentzero.ooo/wiki/design/real-time-loops.html.md): no change of state. Our reading: if a Silent Zero loop closes over a network, its deadline depends on a schedule held in the switches and on synchronised clocks, both outside the kernel; the loop's budget on one machine says nothing about the time a frame needs to arrive. The paper measures a way to make that time nearly constant on wired Ethernet; it proves nothing about it.
- [Many robots](https://silentzero.ooo/wiki/design/many-robots.html.md): the paper's setting is one robot built from networked parts. Our reading: the same mechanism is what robots sharing a wired cell would use; the paper does not test that.

## Related pages

- [Drivers](https://silentzero.ooo/wiki/design/drivers.html.md)
- [Many robots](https://silentzero.ooo/wiki/design/many-robots.html.md)
- [Real-time loops](https://silentzero.ooo/wiki/design/real-time-loops.html.md)
- [Multi-robot coordination](https://silentzero.ooo/wiki/concepts/multi-robot-coordination.html.md)
- [Time-Sensitive Networking (TSN)](https://silentzero.ooo/wiki/concepts/time-sensitive-networking.html.md)
- [DDS](https://silentzero.ooo/wiki/systems/dds.html.md)
- [ROS and ROS 2](https://silentzero.ooo/wiki/systems/ros.html.md)
- [5G latency and jitter against time-aware schedules](https://silentzero.ooo/wiki/sources/2026-rodriguez-martin-impact-5g-latency.html.md)
- [IEEE 802.1: the Time-Sensitive Networking Task Group](https://silentzero.ooo/wiki/sources/nd-ieee-time-sensitive-networking.html.md)
