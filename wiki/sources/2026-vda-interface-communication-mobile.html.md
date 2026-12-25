# VDA 5050 version 3.0.1, the interface between mobile robots and a fleet control

> VDA 5050 3.0.1: still a central fleet control; zones granted with a lease expiry; safety and cybersecurity out of scope. design, read in part.

Source · VDA 2026 · LLM reviewed · updated 2026-12-25 · https://silentzero.ooo/wiki/sources/2026-vda-interface-communication-mobile.html

VDA and VDMA, "Interface for the Communication between Mobile Robots and a Fleet Control", VDA 5050 version 3.0.1, released on GitHub on 2 December 2026. [Repository](https://github.com/VDA5050/VDA5050), file `VDA5050_EN.md` on the branch `release/3.0.1`. Its release notes say it replaces 3.0.0 of 18 March 2026, "introduces no new concepts" and does not change the structure of any message; the notes of 3.0.0 say "New implementations should use 3.0.1". Read in part, from the Markdown file as saved on 25 December 2026: the foreword, §1 to §5, and from §6 the order concept (§6.1.1, §6.1.2), corridor requests (§6.6.10), zones (§6.4), connection (§6.5), operating modes (§6.6.6), path sharing (§6.8), the request mechanism (§6.9) and the certificate action (§6.2.3.3). The message tables of §7 and the other parts of §6 were not read. This is the current version; the version before it is [VDA 5050 version 2.1.0, the interface between AGVs and a master control](https://silentzero.ooo/wiki/sources/2025-vda-interface-communication-automated.html.md).

## What it shows

- **Still one centre.** The aim is "the integration and efficient operation of mobile robot fleets under the supervision of a centralized fleet control system" (§1). The fleet control assigns orders, guides line-guided robots, detects and resolves deadlocks, manages energy and talks to doors and elevators (§5.3). The robot localises itself, executes its routes, executes actions and reports its status (§5.4).
- **Narrower scope than 2.1.0.** The document now says what it is not: not a safety standard, no traffic-management logic ("routing, prioritization, congestion handling, or deadlock resolution"), no allocation of responsibilities, and no cybersecurity measures (§2). The 2.1.0 sentence that autonomous systems are "not completely decentralized (swarm intelligence)" and its requirement of at least 1000 vehicles are absent; a search of the text finds neither "swarm" nor the figure. Our reading: the recommendation no longer states a design size or a position on swarms; it does not say why.
- **Robots that plan their own paths.** Freely navigating robots share an `intermediatePath`, a polyline with estimated arrival times that begins at the robot's position, and a `plannedPath` as NURBS covering at least the current base, through the `state` message or, "for a higher frequency of sharing", the `visualization` topic (§6.8). New in 3.0.0 by its release notes.
- **Zones and leases.** The fleet control alone changes and distributes zone sets (§6.4, §6.4.2). Zone types include `BLOCKED`, `LINE_GUIDED`, `RELEASE`, `COORDINATED_REPLANNING`, `SPEED_LIMIT`, `PRIORITY`, `PENALTY` and directed zones (Tables 6 and 7). Before entering a `RELEASE` or `COORDINATED_REPLANNING` zone, or before leaving an edge's trajectory inside a corridor that needs release, the robot asks in its `state`; the fleet control answers `GRANTED`, `QUEUED`, `REJECTED` or `REVOKED`, optionally with a `leaseExpiry` (§6.4.3, §6.6.10, §6.9). "If the response is not received in time, the mobile robot shall not enter the zone" (§6.4.3); without an answer it behaves as if not granted (§6.9). A release lost inside a `RELEASE` zone leads to the zone's `releaseLossBehavior` (stop, continue or evacuate) or, by default, a stop with a `CRITICAL` error; inside a `COORDINATED_REPLANNING` zone the robot always stops with that error (§6.4.1.1, §6.4.3, §6.9).
- **Base and horizon unchanged.** The released base still cannot be changed once sent, and cancellation is still "considered unreliable" over MQTT and wireless links (§6.1.2).
- **Security, as far as it goes.** Broker configuration must handle protocol security, "but is not addressed within this guideline" (§4.1). An instant action `updateCertificate` lets the fleet control send download links for TLS root certificates and the robot's key pair; the download must itself use TLS, "since the sender of the `instantAction` cannot be verified" (§6.2.3.3).
- **Who is in control.** Table 11 lists per operating mode whether the fleet control is in control: yes in `AUTOMATIC` and `SEMIAUTOMATIC`, no in `INTERVENED`, `MANUAL`, `STARTUP`, `SERVICE` and `TEACH_IN` (§6.6.6).

## How

A protocol recommendation in Markdown with JSON schemas, maintained in a public repository; the Institute for Material Handling and Logistics at KIT leads the development for VDA and VDMA (§0). Non-binding (§2). It reports no implementation or measurement.

## Limits

What the document says: it is optional and non-binding, and it leaves out safety requirements, traffic-management algorithms, other interfaces, project procedures, responsibilities and cybersecurity (§2).

A careful reader adds:

- **Partial reading.** The message tables (§7) were not read, so field-level details here rest on §6.
- **A sender the robot cannot verify.** The certificate section admits that the robot cannot verify who sent an instant action (§6.2.3.3). Our reading: in this protocol the robot's trust in an order rests on the broker and TLS, not on anything in the message.
- **Requests flow one way.** Every request comes from the robot and every decision from the fleet control (§6.9). Robots do not negotiate with one another in this protocol.

## Against the wiki

- [VDA 5050 version 2.1.0, the interface between AGVs and a master control](https://silentzero.ooo/wiki/sources/2025-vda-interface-communication-automated.html.md): **replaces** it as the current version, and drops the swarm sentence and the 1000-vehicle requirement found there.
- [The broker](https://silentzero.ooo/wiki/design/broker.html.md): **extends** as a neighbouring pattern. Permission to enter a zone or a corridor is requested, granted with a lease, revocable, and denied by default when no answer comes. Our reading: in form, close to the time-limited, revocable grants the broker hands out; but the grant is a message from a central server the robot trusts, not a capability the robot's kernel enforces.
- [The safety path](https://silentzero.ooo/wiki/design/safety-path.html.md): **confirms** the split. The document "shall not be regarded or applied as a safety standard" (§2); without an answer the robot does not enter, and a lost release leads to the behaviour defined beforehand, by default a stop (§6.4.3, §6.9).
- [ROS and ROS 2](https://silentzero.ooo/wiki/systems/ros.html.md), [DDS](https://silentzero.ooo/wiki/systems/dds.html.md): **touches**. MQTT and JSON through a broker; the document mentions neither ROS nor DDS.
- [Multi-robot coordination](https://silentzero.ooo/wiki/concepts/multi-robot-coordination.html.md): the current reference for coordination from a centre, now with self-planning robots that report their intended paths.

## For Silent Zero

Our reading: the default-deny rules (no answer means no entry; a lost lease means stop) are what a robot under Silent Zero would enforce locally anyway, and they fit a local loop that does not depend on the network. A fleet control is outside the robot's trust boundary; its orders and grants are untrusted inputs to the robot's own [The broker](https://silentzero.ooo/wiki/design/broker.html.md), and the robot's safety loop does not wait for them. [Many robots](https://silentzero.ooo/wiki/design/many-robots.html.md) takes this up. No `design/` page changes state.

## Sources

- [VDA 5050 version 2.1.0, the interface between AGVs and a master control](https://silentzero.ooo/wiki/sources/2025-vda-interface-communication-automated.html.md)

## Related pages

- [Many robots](https://silentzero.ooo/wiki/design/many-robots.html.md)
- [The broker](https://silentzero.ooo/wiki/design/broker.html.md)
- [The safety path](https://silentzero.ooo/wiki/design/safety-path.html.md)
- [Multi-robot coordination](https://silentzero.ooo/wiki/concepts/multi-robot-coordination.html.md)
- [DDS](https://silentzero.ooo/wiki/systems/dds.html.md)
- [ROS and ROS 2](https://silentzero.ooo/wiki/systems/ros.html.md)
