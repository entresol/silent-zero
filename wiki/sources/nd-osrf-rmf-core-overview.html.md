# Open Robotics (undated): RMF Core Overview, in "Programming Multiple Robots with ROS 2"

> Open-RMF’s core: one traffic schedule for all fleets, negotiation between fleet managers, a judge chosen by the integrator. design, full text.

Source · LLM reviewed · updated 2026-12-25 · https://silentzero.ooo/wiki/sources/nd-osrf-rmf-core-overview.html

Chapter "RMF Core Overview" of the online book *Programming Multiple Robots with ROS 2*, published by the Open Source Robotics Foundation. [Chapter](https://osrf.github.io/ros2multirobotbook/rmf-core.html). The page carries no date; the book's repository (`osrf/ros2multirobotbook`, file `src/rmf-core.md`) shows 13 commits from May 2020 to its last edit on 7 January 2025 (GitHub commit history, checked 25 December 2026). Read in full as saved on 25 December 2026. The page describes the first generation of Open-RMF; the project is designing a next generation ([Traffic Management Interfaces for the Next Generation (Open-RMF)](https://silentzero.ooo/wiki/sources/2025-grey-traffic-management-interfaces.html.md)).

## What it shows

- **Scope.** An umbrella term for open specifications and software tools for the integration and interoperability of robots, building infrastructure and user interfaces. Its core holds `rmf_traffic` (scheduling and traffic management), a task planner, battery estimation and the ROS 2 adapters.
- **One schedule for all fleets.** Conflicts between mobile robots are handled at two levels, prevention and resolution. For prevention, every fleet manager in a deployment must report the expected itineraries of its vehicles to a traffic schedule database, and can then plan routes that avoid any other vehicle, "no matter which fleet they belong to". The schedule is "a centralized database of all the intended robot traffic trajectories in a facility"; it holds intentions, looks into the future, and notifies fleets of conflicts.
- **Negotiation between fleet managers.** When the schedule detects a coming conflict, the fleet managers concerned negotiate: each submits its preferred itineraries and responds with itineraries that accommodate the others, and "a third-party judge (deployed by the system integrator)" chooses the set to follow. An urgent task can post a deliberate conflict and force a negotiation, with the judge set to favour the high-priority participant.
- **Four levels of control.** Each fleet connects through a fleet adapter. *Full control* gives RMF the paths of every robot; *traffic light* gives status and pause and resume; *read only* gives status and intended path but no control; with *no interface* the fleet cannot take part and "will likely result in deadlocks". Any shared space may hold at most one read-only fleet, because two or more make avoiding deadlock "nearly impossible".
- **State of the code at the time of writing.** A reusable C++ API (with Python bindings) exists for full control; a preliminary ROS 2 message API for read only; none yet for traffic light, which integrators must build on the core schedule and negotiation APIs. The table above it marks traffic light "(API available)"; the chapter contradicts itself here.

## How

A chapter of documentation, explaining the design of the project's own software. It reports no measurement and names no deployment.

## Limits

What the chapter says: the route planner serves vehicles that behave like AGVs on a predetermined grid; a similar utility for AMRs that plan around unanticipated obstacles is intended "in the future".

A careful reader adds:

- **Undated.** The text may describe an older state of the code than the repositories today.
- **Negotiation between fleet managers, not robots.** The parties in a negotiation are the fleet managers; the robots take no part, and a judge chosen by the integrator decides. Our reading: the coordination is distributed across vendors' fleet managers but rests on one shared schedule and one judge.
- **No adversary.** The chapter assumes each fleet reports its itineraries honestly. What happens when a fleet manager reports false intentions is not discussed.

## Against the wiki

- [ROS and ROS 2](https://silentzero.ooo/wiki/systems/ros.html.md): **extends**. The chapter belongs to a book on programming multiple robots with ROS 2, and RMF ships ROS 2 adapters (`rmf_ros2`). Our reading: Open-RMF is the multi-fleet layer of the ROS 2 ecosystem; the page on ROS does not yet name it.
- [The broker](https://silentzero.ooo/wiki/design/broker.html.md): **touches**. Our reading: the judge that picks itineraries is a central authority over shared space, as the broker is over authority on one robot; the chapter describes no capabilities and no check against an attacker.
- [Byzantine faults](https://silentzero.ooo/wiki/concepts/byzantine-faults.html.md): the design assumes honest participants; a fleet that lies about its itineraries is outside it.
- [VDA 5050 version 2.1.0, the interface between AGVs and a master control](https://silentzero.ooo/wiki/sources/2025-vda-interface-communication-automated.html.md): **neighbour**. VDA 5050 coordinates the vehicles of one master control; RMF coordinates several fleet managers. Our reading: each of these may run its own master control.
- [Multi-robot coordination](https://silentzero.ooo/wiki/concepts/multi-robot-coordination.html.md): the reference case for coordination across fleets of different vendors.

## For Silent Zero

Our reading: RMF sits above the robot, between fleet managers. A robot under Silent Zero takes part through its fleet's adapter and receives paths, or pause and resume commands, as untrusted inputs. Nothing here asks the robot's operating system for more than a network client and a loop that stops on its own. [Many robots](https://silentzero.ooo/wiki/design/many-robots.html.md) takes this up. No `design/` page changes state.

## Related pages

- [Many robots](https://silentzero.ooo/wiki/design/many-robots.html.md)
- [The broker](https://silentzero.ooo/wiki/design/broker.html.md)
- [Byzantine faults](https://silentzero.ooo/wiki/concepts/byzantine-faults.html.md)
- [Multi-robot coordination](https://silentzero.ooo/wiki/concepts/multi-robot-coordination.html.md)
- [ROS and ROS 2](https://silentzero.ooo/wiki/systems/ros.html.md)
- [Traffic Management Interfaces for the Next Generation (Open-RMF)](https://silentzero.ooo/wiki/sources/2025-grey-traffic-management-interfaces.html.md)
- [VDA 5050 version 2.1.0, the interface between AGVs and a master control](https://silentzero.ooo/wiki/sources/2025-vda-interface-communication-automated.html.md)
