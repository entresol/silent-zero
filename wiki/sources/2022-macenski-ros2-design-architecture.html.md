# ROS 2, design and uses in the wild

> ROS 2 described by its makers: an SDK on DDS, layers rcl and rmw, quality levels, latency on Linux, five case studies. survey, full text.

Source · Macenski et al. 2022 · LLM reviewed · updated 2026-12-11 · https://silentzero.ooo/wiki/sources/2022-macenski-ros2-design-architecture.html

Steven Macenski (Samsung Research America), Tully Foote, Brian Gerkey, Chris Lalancette and William Woodall (all Open Robotics at the time). "Robot Operating System 2: Design, architecture, and uses in the wild", *Science Robotics* 7(66), 2022. Read: the accepted manuscript on arXiv (2211.07752), in full. The authors are among the people who build ROS 2; the review describes their own system.

## What it shows

- **What ROS 2 is, in its makers' words.** "A software platform for developing robotics applications, also known as a robotics software development kit (SDK)", under the Apache 2.0 licence, with a federated ecosystem of packages released by their own contributors (§III). It falls into three parts: the middleware ("the plumbing"), algorithms, and developer tools (§III-A). Beyond its name, the paper never describes it as an operating system; it runs on Linux, Windows and macOS (Table I).
- **Why ROS 2.** ROS 1 was popularised by Willow Garage, a robotics incubator, as a research platform; "security, network topology, and system up-time were not prioritized". It had a single point of failure in its central name server, no built-in security, and trouble over lossy links, and patches to fix this were compromises (§I, §II).
- **The layers.** Client libraries per language sit on `rcl`, a common C library; below it `rmw`, the middleware interface, which vendors implement so that the middleware can be swapped without code changes. All supported `rmw` implementations at the time were based on DDS, the OMG's Data Distribution Service; a few community ones use other transports (§III-D, Fig. 2). Communication patterns are topics (publish-subscribe), services and actions, organised under nodes (§III-C).
- **Design principles.** Distribution, abstraction, asynchrony and modularity. The authors concede that asynchrony "can also make it more difficult to achieve deterministic execution", and that a special-purpose monolithic solution can be more efficient (§III-B1).
- **Requirements claimed.** The paper names security (authentication, encryption, access control, through DDS-Security and the SROS2 tools, §III-G), embedded systems (a full ROS 2 stack "is not expected to run on small embedded devices"; micro-ROS covers microcontrollers), real time ("APIs for developers of real-time systems to enforce application-specific constraints"), and product readiness, with Apex.AI's ISO 26262 certification of its ROS 2-based software named as one result (§III-B2).
- **Quality.** 44 design articles and 7 REPs, 32,000 to 33,000 tests in continuous integration, and 45 packages at the highest of the quality levels, Quality Level 1, at the time of writing (§III-E).
- **Measured latency.** The authors ran one publisher and one subscriber at 1,000 messages per second on a desktop Intel i7 under Fedora 34 with CycloneDDS. Intra-process communication stays below 1 ms at the 95th percentile for messages below 8 MB; between processes, below 1 ms up to 1 MB and 7.85 ms at 8 MB. DDS defaults handle messages over 1 MB poorly (§III-F, Fig. 3a).
- **Case studies.** The authors describe five companies or missions, qualitatively and from interviews: a quadruped maker (about 90% of its software on ROS 2), a marine robot company that uses ROS 2 as a common data bus for payloads while its own core software runs on DDS directly, a drone autopilot company, NASA's VIPER rover (ROS 2 and Gazebo in ground operations and simulation, about 312 open-source ROS 2 packages reused), and a warehouse fleet operator that scaled from 25 to more than 100 robots per site after moving to ROS 2 (§IV).

## How

A review article: architecture described from the project's own documentation, two network benchmarks on Linux, and case studies built "based on interviews, customer experiences, and codebases analyzed during the study" (§IV).

## Limits

The authors say the principles have trade-offs, determinism among them (§III-B1). A careful reader adds:

- **The makers describe their own system.** The case studies' savings and engineer-years are the companies' own estimates, which the authors quote.
- **Real time as an API.** The paper offers no worst-case figure; the latency measurements are percentiles on a desktop under a general-purpose OS.
- **Where ROS 2 runs in the case studies.** On the drone and the marine robot, ROS 2 sits beside or above the flight and core software; on VIPER it runs in ground operations and simulation. Our reading: in these cases ROS 2 is the integration layer around a core that runs without it.

## Against the wiki

- [ROS and ROS 2](https://silentzero.ooo/wiki/systems/ros.html.md): the page's main source for what ROS 2 is and how it is layered.
- [DDS](https://silentzero.ooo/wiki/systems/dds.html.md): why ROS 2 chose DDS (UDP transport, distributed discovery, a security standard).
- [how Apex.AI certified ROS 2](https://silentzero.ooo/wiki/sources/2021-pangercic-apex-ros2-iso26262.html.md): the certification the paper names as evidence of product readiness; that source shows it applies to a reduced fork.

## For Silent Zero

The paper confirms the glossary's reading of ROS 2 as middleware. Its makers call it an SDK, and it runs as processes on a host OS. Our reading: everything ROS 2 promises about security and timing it delivers from inside the processes of that host OS, so it inherits whatever the kernel below allows. No `design/` page changes state.

## Related pages

- [DDS](https://silentzero.ooo/wiki/systems/dds.html.md)
- [ROS and ROS 2](https://silentzero.ooo/wiki/systems/ros.html.md)
- [how Apex.AI certified ROS 2](https://silentzero.ooo/wiki/sources/2021-pangercic-apex-ros2-iso26262.html.md)
