# the (in)security of Secure ROS 2

> Four vulnerabilities in SROS2 found by model checking and exploited on robot testbeds; a defence by broadcast encryption. test, full text.

Source · Deng et al. 2022 · LLM reviewed · updated 2026-12-11 · https://silentzero.ooo/wiki/sources/2022-deng-insecurity-secure-ros2.html

Gelei Deng, Guowen Xu, Yuan Zhou, Tianwei Zhang and Yang Liu (Nanyang Technological University). "On the (In)Security of Secure ROS2", ACM CCS 2022. Read in full.

## What it shows

- **Four vulnerabilities in SROS2**, the security tools ROS 2 builds on DDS-Security, found by model checking (abstract, §5): V1 permission file replacement, V2 an outdated node service, V3 a default misconfiguration of DDS quality-of-service parameters that leaks which nodes and topics exist, and V4 inference from permission files, which the authors trace to code that ignores the principle of least privilege.
- **Exploited.** On simulated and physical multi-robot testbeds running workloads from Open Robotics and Amazon AWS Robotics, an adversary could "totally invalidate the security protection offered by SROS2", gain unauthorised permissions or steal information (abstract). The authors report that a single malicious actor could terminate the whole system and make benign robots crash (§1).
- **Partly known before.** For V3 the authors note earlier reports as CVE-2019-19625 and CVE-2019-19627, whose patches had not been merged into the main line at the time of writing (§5.3).
- **A defence.** A redesign of access control with private broadcast encryption, checked with ProVerif and the same model checker (§7). The findings were reported to Open Robotics and acknowledged; temporary mitigations went into the ROS 2 testing version, and the authors write that their mitigation was implemented in the latest SROS2 (abstract, §1).

## How

Key functions of the ROS 2 client library and its DDS middleware were located with a code property graph, abstracted into a model in CSP#, and checked with the PAT model checker against requirements derived from the official ROS 2 threat model (§4). Counterexamples were then confirmed on testbeds.

## Limits

A careful reader adds:

- **A model of the code, not the code.** The model checker proves properties of an abstraction; what it misses, it cannot find. The authors say they aim "for soundness instead of completeness" (§4.4). The authors' defence is checked the same way.
- **Middleware only.** The adversary is one robot of the multi-robot system, fully under its control and free to act locally, attacking the others through ROS 2 communication (§3.2). Attacks on the other robots' operating systems are not studied; function-level bugs and side channels are excluded (§4.4).
- **2022 state.** Which of the four are fixed in current releases is not established here.

## Against the wiki

- [ROS and ROS 2](https://silentzero.ooo/wiki/systems/ros.html.md): ROS 2's security sits in the middleware and has been broken there.
- [DDS](https://silentzero.ooo/wiki/systems/dds.html.md): DDS-Security is the base SROS2 configures.

## For Silent Zero

Our reading: the paper shows that access control between ROS 2 nodes is enforced by libraries inside the same processes it is meant to restrain, configured by files on a shared filesystem. In Silent Zero terms that is authority without a [Reference monitor](https://silentzero.ooo/wiki/concepts/reference-monitor.html.md) beneath it. The [The broker](https://silentzero.ooo/wiki/design/broker.html.md) page's argument for authority held by the kernel and a small broker is supported; its state does not change.

## Related pages

- [The broker](https://silentzero.ooo/wiki/design/broker.html.md)
- [Reference monitor](https://silentzero.ooo/wiki/concepts/reference-monitor.html.md)
- [DDS](https://silentzero.ooo/wiki/systems/dds.html.md)
- [ROS and ROS 2](https://silentzero.ooo/wiki/systems/ros.html.md)
