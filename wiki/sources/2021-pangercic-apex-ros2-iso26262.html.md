# how Apex.AI certified ROS 2

> A vendor’s fork of ROS 2 certified to ISO 26262 ASIL D: 24 packages, static memory, full MC/DC coverage. report, slides only.

Source · Pangercic 2021 · LLM reviewed · updated 2026-12-11 · https://silentzero.ooo/wiki/sources/2021-pangercic-apex-ros2-iso26262.html

Dejan Pangercic (Apex.AI). "How Apex.AI Certified ROS 2 According to ISO 26262 ASIL D", a talk to the technical steering committee of the Autoware Foundation, April 2021 (venue and date from the pool). Read: the slides. They are a vendor's account; the certificate itself was not read.

## What it shows

- **What was certified is a fork.** The talk describes the certification of Apex.OS Cert, Apex.AI's fork of ROS 2, to ISO 26262 up to ASIL D; the slides list ISO 26262 as a Safety Element out of Context and name TÜV in the evidence step. The talk's own words: "the process of certification improved the quality of Apex.AI fork of ROS2".
- **What it took, per package.** Reduce the feature set; make APIs memory-static and remove blocking calls and recursion; static code analysis; full statement, branch and MC/DC coverage; design notation; control and data flow analysis; requirements traceability; FMEA; tests on the target. 24 packages, ROS 2's and Apex.OS's own, were selected for the first release, and "close to 100 safety artifacts" were produced for the certification body.
- **Coverage.** Reaching 100% line, branch and MC/DC coverage took about 3,000 new tests on top of 1,500 existing ones. Heavily templated modern C++ made this tedious; a commercial coverage tool could not parse some constructs.
- **Real-time gaps of ROS 2, as the vendor lists them.** Memory allocated at run time through standard containers and exceptions; no control over thread priorities, scheduling and pinning; blocking calls and a risk of deadlocks; and scheduling "based on readiness of data (executor)". Apex.OS replaces these with its own containers, threads and a real-time DDS.

## How

Slides from an industry talk; no method beyond the vendor's process description.

## Limits

A careful reader adds:

- **The vendor's word.** No certificate number or date is shown, though a slide gives the scope of the first round: about 65,000 lines of code, 14 person-years, and TÜV NORD as auditor; the current status of the product was not checked.
- **Not ROS 2 as people install it.** The certified artefact is a reduced fork with its own containers, threading and middleware, not the open ROS 2 distribution.
- **Safety element out of context.** An SEooC certificate states assumptions about the system it will sit in; the integrator still has to meet them.

## Against the wiki

- [ROS 2, design and uses in the wild](https://silentzero.ooo/wiki/sources/2022-macenski-ros2-design-architecture.html.md): the ROS 2 review names this certification as a result of ROS 2's product readiness. The slides show that it covers a cut-down fork.
- [Safety certification](https://silentzero.ooo/wiki/concepts/safety-certification.html.md): an example of a middleware certified to ASIL D as an SEooC.
- [ROS and ROS 2](https://silentzero.ooo/wiki/systems/ros.html.md): the gap between ROS 2 and a certifiable subset.

## For Silent Zero

Our reading: to certify ROS 2, a company cut it down to 24 packages, ROS 2's and its own, with static memory and no blocking calls, a minimum of the middleware, far from the ecosystem people install. That supports keeping safety functions out of the ROS graph and letting a small, separate loop carry them, as [The safety path](https://silentzero.ooo/wiki/design/safety-path.html.md) does. No state changes.

## Related pages

- [The safety path](https://silentzero.ooo/wiki/design/safety-path.html.md)
- [Safety certification](https://silentzero.ooo/wiki/concepts/safety-certification.html.md)
- [ROS and ROS 2](https://silentzero.ooo/wiki/systems/ros.html.md)
- [ROS 2, design and uses in the wild](https://silentzero.ooo/wiki/sources/2022-macenski-ros2-design-architecture.html.md)
