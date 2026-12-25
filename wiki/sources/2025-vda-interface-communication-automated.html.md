# VDA 5050 version 2.1.0, the interface between AGVs and a master control

> VDA 5050 2.1.0: AGVs and a central master control; “not completely decentralized (swarm intelligence)”. design, full text.

Source · VDA 2025 · LLM reviewed · updated 2026-12-25 · https://silentzero.ooo/wiki/sources/2025-vda-interface-communication-automated.html

Verband der Automobilindustrie (VDA), "Interface for the communication between automated guided vehicles (AGV) and a master control", VDA 5050 version 2.1.0, January 2025, 68 pages, written with the VDMA (§1). [PDF](https://www.vda.de/dam/jcr:f0c9c019-1506-4dee-998a-e92723fbf025/VDA5050-V2p1p0.pdf). The project's GitHub repository dates the 2.1.0 release to 19 August 2024; the PDF read here carries January 2025. Read in full; the field tables of §6.6 to §6.15 were read where they bear on control, safety and connection loss, and skimmed otherwise. The figures did not extract as text.

Version 2.1.0 is no longer current. The repository lists 3.0.0 (18 March 2026) and 3.0.1 (2 December 2026), which renames the master control a "fleet control" and drops two of the statements below; see [VDA 5050 version 3.0.1, the interface between mobile robots and a fleet control](https://silentzero.ooo/wiki/sources/2026-vda-interface-communication-mobile.html.md).

## What it shows

- **One centre.** The recommendation defines how a central master control and AGVs exchange order and status data in intralogistics (p. 2). "The master control provides orders and coordinates the AGVs traffic" (§3). Its functions include assigning orders, route calculation, detecting and resolving deadlocks, traffic control and communication with doors, gates and elevators; the AGV's functions are localisation, navigation along its routes, executing actions and reporting its status (§5).
- **Not a swarm.** The scope says autonomous vehicles solve problems on their own with their sensors and algorithms, but "Autonomous systems are not completely decentralized (swarm intelligence) and have defined behavior through predefined rules" (§3). The protocol specifies only the communication between master control and AGV and excludes that with peripheral equipment such as a gate (§6); our reading is that messages from vehicle to vehicle have no place in it.
- **Size and transport.** The interface is designed for the control of "min. 1000 vehicles", over wireless networks with connection failures and message loss in mind, using MQTT 3.1.1 or later with JSON (§4). The topics `order`, `instantActions`, `state`, `factsheet` and `visualization` use QoS 0 (best effort), `connection` QoS 1 (§6.2). "Protocol security needs to be taken into account by broker configuration" is the whole of its security text (§6.2).
- **Base and horizon.** An order is a graph of nodes and edges. The released part, the "base", is what the AGV may drive; the unreleased "horizon" is the planned route beyond it. The AGV stops at the last released node, the decision point, unless the base is extended (§6.6.1, §6.6.2). Because MQTT is asynchronous and the radio unreliable, the base cannot be changed once sent, the master control must assume it has been driven, and cancellation is "also considered unreliable" (§6.6.2).
- **On losing the link.** A disconnected AGV keeps its order and drives it up to the last released node (§6.2). The glossary separates guided vehicles, which finish their base and stop, from free-navigation vehicles, which plan their own path and can continue their journey (§8.1). Disconnection is detected through the broker's last-will message and a heartbeat between broker and client, whose interval "should be set around 15 seconds" (§6.14). The AGV sends its state on events or at least every 30 seconds (§6.10).
- **Safety stays on the vehicle.** The state reports an e-stop with its kind of acknowledgement and a protective-field violation (`safetyState`, §6.10.6). In modes `MANUAL`, `SERVICE` and `TEACHIN` the master control is not in control of the AGV (Table 1). The applicable documents include DIN EN ISO 3691-4 on driverless trucks (§3.1).

## How

An industry recommendation, written as a protocol specification with message tables, state diagrams and JSON schemas kept in the public repository; if schema and document differ, the document applies (§6). It is non-binding (disclaimer, p. 2). It reports no implementation, test or measurement.

## Limits

What the document says: it is non-binding, its statements "do not claim to be exhaustive" (p. 2), and leaves out the configuration of routes, interfaces to peripherals, the detailed specification for freely navigating vehicles and the integration of proprietary systems (§2, §3, §5).

A careful reader adds:

- **The 1000 vehicles are a design requirement.** The document reports no deployment and no fleet of that size.
- **Security is delegated.** Orders arrive at QoS 0 through a broker, and the document defines no authentication of the master control to the vehicle. Our reading: whoever can publish on a vehicle's `order` topic commands it, unless the broker's configuration prevents it.
- **Superseded.** The swarm sentence and the 1000-vehicle requirement are not in version 3.0.1 (searched in its text); which version a given fleet runs is a question for each deployment.

## Against the wiki

- [The safety path](https://silentzero.ooo/wiki/design/safety-path.html.md): **extends**. The interface only reports e-stop and protective-field state from the vehicle (§6.10.6) and defines no safety command from the master control. Our reading: the central planner never holds the safety function, the same split the page describes for one robot, one level up, between a fleet planner and the vehicle.
- [The broker](https://silentzero.ooo/wiki/design/broker.html.md): **touches**. The master control releases the route in pieces that cannot be taken back (§6.6.2). Our reading: a form of authority granted piecewise; since the document defines no check on the vehicle that an order comes from an entitled sender, it is no capability system.
- [ROS and ROS 2](https://silentzero.ooo/wiki/systems/ros.html.md), [DDS](https://silentzero.ooo/wiki/systems/dds.html.md): **touches**. VDA 5050 uses MQTT through a central broker; the document mentions neither DDS nor ROS.
- [Cohesix](https://silentzero.ooo/wiki/systems/cohesix.html.md): **touches**. A second design with one central authority over many machines, here for vehicles rather than AI hosts.
- [Byzantine faults](https://silentzero.ooo/wiki/concepts/byzantine-faults.html.md): no faulty or hostile vehicle is modelled; the document considers lost messages and lost connections only.
- [Multi-robot coordination](https://silentzero.ooo/wiki/concepts/multi-robot-coordination.html.md): the reference case for coordination from a centre.

## For Silent Zero

Our reading: a robot under Silent Zero that joins such a fleet is one AGV client. It receives orders from outside, which the broker on the robot must treat as untrusted input, and it keeps its own safety loop whatever the master control sends. Nothing in the recommendation needs more from the robot's operating system than a network client and a local loop that stops at the decision point. [Many robots](https://silentzero.ooo/wiki/design/many-robots.html.md) takes this up. No `design/` page changes state.

## Related pages

- [Many robots](https://silentzero.ooo/wiki/design/many-robots.html.md)
- [The broker](https://silentzero.ooo/wiki/design/broker.html.md)
- [The safety path](https://silentzero.ooo/wiki/design/safety-path.html.md)
- [Byzantine faults](https://silentzero.ooo/wiki/concepts/byzantine-faults.html.md)
- [Multi-robot coordination](https://silentzero.ooo/wiki/concepts/multi-robot-coordination.html.md)
- [Cohesix](https://silentzero.ooo/wiki/systems/cohesix.html.md)
- [DDS](https://silentzero.ooo/wiki/systems/dds.html.md)
- [ROS and ROS 2](https://silentzero.ooo/wiki/systems/ros.html.md)
- [Open Robotics (undated): RMF Core Overview, in "Programming Multiple Robots with ROS 2"](https://silentzero.ooo/wiki/sources/nd-osrf-rmf-core-overview.html.md)
- [Traffic Management Interfaces for the Next Generation (Open-RMF)](https://silentzero.ooo/wiki/sources/2025-grey-traffic-management-interfaces.html.md)
- [VDA 5050 version 3.0.1, the interface between mobile robots and a fleet control](https://silentzero.ooo/wiki/sources/2026-vda-interface-communication-mobile.html.md)
