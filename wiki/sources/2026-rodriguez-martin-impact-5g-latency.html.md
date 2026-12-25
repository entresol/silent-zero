# 5G latency and jitter against time-aware schedules

> 5G in a TSN path: worst delay 18.41 ms against 40.53 µs wired; determinism only with a 15 ms offset. measurement, full text.

Source · Rodriguez-Martin et al. 2026 · LLM reviewed · updated 2026-12-25 · https://silentzero.ooo/wiki/sources/2026-rodriguez-martin-impact-5g-latency.html

Pablo Rodriguez-Martin, Oscar Adamuz-Hinojosa, Pablo Muñoz, Julia Caleya-Sanchez and Pablo Ameigeiras (University of Granada), "Impact of 5G Latency and Jitter on TAS Scheduling in a 5G-TSN Network: An Empirical Study". Preprint, arXiv 2603.07309, version 3 of 17 March 2026; the arXiv comment names the IEEE Internet of Things Journal, without saying whether the paper was accepted. It extends a conference paper by the same group. [arXiv](https://arxiv.org/abs/2603.07309).

## What it shows

- **The setting.** Factories want wireless access for mobile robots and want to keep the timing of a wired TSN backbone. In the architecture the paper studies, a 5G system acts as a virtual TSN switch between two wired TSN switches, and a time-aware shaper (802.1Qbv) schedules traffic at both (§I, §II-A).
- **The cost of the radio, measured.** On a wired TSN path the delay-critical flow had a maximum delay of 40.53 µs and a jitter of 29.54 µs. With 5G in the path the maximum rose to 18.41 ms and the jitter, at the 99.9th percentile, to 10.5 ms (§VI, before Experiment 1). The 5G delays averaged 6.39 to 7.21 ms, with a minimum of 4.5 ms; the authors take the 99.9th percentile, just below 15 ms, as the "upper bound" for the 5G contribution (§VI-A).
- **Determinism needs an offset, and the offset costs latency.** The receiving switch's window must open later than the sending switch's by at least that high-percentile delay. With an offset above 15 ms every packet in the experiment was sent within one window; at 15 ms or less some packets slipped to the next cycle, which adds about one network cycle (30 ms) of delay and makes the delay distribution bimodal. The authors chose 20 ms (§VI-B). They state as a general condition that the network cycle minus the window must exceed the 5G jitter (§VIII).
- **More traffic widens the spread.** Several delay-critical flows of the same priority, with windows of up to 1.75 ms, raised the average 5G delay to 10.27 to 17.79 ms and the worst observed to over 23 ms (§VI-D). Best-effort load in the radio system interfered as well. At 700 to 750 Mbit/s a few packets missed their window, at 800 Mbit/s delays exceeded 50 ms, and from 850 to 980 Mbit/s they reached up to 800 ms. The authors attribute this to the 5G system's only relative prioritisation, with shared resources (§VI-E).
- **A class not met.** The paper addresses cyclic-synchronous traffic and leaves isochronous traffic aside, because its requirements "cannot currently be met" by existing 5G deployments, citing other work (§II-B).
- **Clock synchronisation over 5G.** The translators at both ends of the 5G system carry PTP in transparent-clock mode, adding the residence time inside 5G to each message; the paper cites 3GPP's requirement of at most 900 ns of clock drift contribution and another study's measured 500 ns (§II-E). It does not measure synchronisation error itself.

## How

The authors' testbed has a software-defined 5G base station and core on one PC (Amarisoft, band n78, 50 MHz), two Quectel modems as user equipment, inside a Faraday cage. Four Safran WR-Z16 switches (FPGA plus a dual-core Cortex-A9) act as the two TSN switches and the two translators, and a fifth distributes the 5G grandmaster clock between the translators; each port has four hardware queues of 6.6 kB; two Safran SecureSync 2400 servers supply the grandmaster clocks of the TSN and the 5G domain, and PTP between the two TSN switches runs at one message per second. Layer-2 traffic is tunnelled over IP with VXLAN because the modems offer no Ethernet sessions. Delay is taken from time stamps at the switches' output ports. Five experiments, each of at least 30 minutes, sweep send rate, offset, cycle length, competing flows and background load; downlink only (§V).

## Limits

The authors state:

- The 99.9th percentile is not universal; it depends on the 5G configuration, the signal quality and the load, and must be estimated for each deployment (§VI-A).
- Only downlink traffic is analysed (§V-A); isochronous traffic is future work (§VIII).
- The testbed simplifies the architecture to one translator on each side (§V-A).

A careful reader adds:

- **A percentile is called a bound.** The paper's "upper bound" is the 99.9th percentile of an observed distribution; the maximum observed (18.41 ms) lies above it. Determinism in the paper's sense holds for the packets of the experiment, not as a guarantee.
- **A shielded radio.** A Faraday cage, one base station and two modems remove interference and movement. Mobility, for autonomous mobile robots, is what the paper names as the reason for 5G in the first place (Abstract).
- **No robot.** The flows are generated traffic; no control loop runs over the link.

## Against the wiki

- [Time-Sensitive Networking for robotics](https://silentzero.ooo/wiki/sources/2018-gutierrez-time-sensitive-networking.html.md): **extends**. That paper measured sub-microsecond jitter with the shaper on wired Ethernet; this one shows that with a 5G segment in the path the same mechanism keeps order only by adding a delay offset of about 20 ms and loses determinism under load.
- [Real-time loops](https://silentzero.ooo/wiki/design/real-time-loops.html.md): **extends**. The page's measurements are on one machine. Our reading: a loop that waits for a message over 5G in this setting would see delays of 4.5 to beyond 18 ms, more under load, against the 20 ms period of a 50 Hz loop.
- [Time-Sensitive Networking (TSN)](https://silentzero.ooo/wiki/concepts/time-sensitive-networking.html.md), [Multi-robot coordination](https://silentzero.ooo/wiki/concepts/multi-robot-coordination.html.md): source for both pages; for the limit that timing guarantees weaken over wireless links.

## For Silent Zero

- [Real-time loops](https://silentzero.ooo/wiki/design/real-time-loops.html.md): no change of state. Our reading: a hard deadline for a loop on one robot cannot rest on a wireless link of this kind; coordination between mobile robots over such a link has to tolerate tens of milliseconds and occasional far larger delays.
- [Many robots](https://silentzero.ooo/wiki/design/many-robots.html.md): the paper supports the point that wired and wireless coordination differ in kind. Our reading: what crosses the radio between robots belongs to the slow, tolerant side of the design; the fast loops stay on each machine.

## Related pages

- [Many robots](https://silentzero.ooo/wiki/design/many-robots.html.md)
- [Real-time loops](https://silentzero.ooo/wiki/design/real-time-loops.html.md)
- [Multi-robot coordination](https://silentzero.ooo/wiki/concepts/multi-robot-coordination.html.md)
- [Time-Sensitive Networking (TSN)](https://silentzero.ooo/wiki/concepts/time-sensitive-networking.html.md)
- [IEEE 802.1: the Time-Sensitive Networking Task Group](https://silentzero.ooo/wiki/sources/nd-ieee-time-sensitive-networking.html.md)
- [Time-Sensitive Networking for robotics](https://silentzero.ooo/wiki/sources/2018-gutierrez-time-sensitive-networking.html.md)
