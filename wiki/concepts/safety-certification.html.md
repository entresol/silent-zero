# Safety certification

> Proof versus certificate: what a certified kernel, a robot stack and seL4 each state; no certified seL4 product in the sources; ELISA’s aim for Linux; EU Machinery Regulation on learned safety functions; the 2025 revision of ISO 10218.

Concept · LLM reviewed · updated 2026-12-11 · 9 sources · https://silentzero.ooo/wiki/concepts/safety-certification.html

Certification is "a process to assess a system against a pre-existing standard", with verification typically a key component among other requirements ([seL4 Foundation: seL4 proofs and certification](https://silentzero.ooo/wiki/sources/nd-sel4-proofs-certification.html.md)). A proof of code and a certificate for a product are different things: our reading is that the proof is evidence and the certificate is the result of an assessment against a standard. The sources name IEC 61508 (listed for industrial automation), ISO 13849, ISO 26262 (road vehicles) and DO-178C (airborne software). In NVIDIA's account the final system certificate comes from a third-party certification agency.

## State, November 2026

- **A certified separation kernel exists as a product.** SYSGO lists PikeOS 5.1.3 for DO-178C DAL A, ISO 26262-6 ASIL D, IEC 61508 SIL 3 and others, pre-certified by TÜV SÜD; it gives no scopes ([SYSGO: PikeOS safety certification](https://silentzero.ooo/wiki/sources/nd-sysgo-safety-certification.html.md), [PikeOS](https://silentzero.ooo/wiki/systems/pikeos.html.md)).
- **A robot stack is on the way to certification.** TÜV Rheinland is inspecting NVIDIA's Halos for Robotics for certification readiness, and TÜV SÜD has inspected the Thor chip and Halos Core for the automotive standard ISO 26262. NVIDIA's lab issues an inspection certificate that a partner takes to a certification body for the final system certificate. No robotics certificate is claimed in the sources ([Halos for Robotics, the announcement](https://silentzero.ooo/wiki/sources/2026-nvidia-announces-halos-robotics.html.md), [Inside Halos for Robotics](https://silentzero.ooo/wiki/sources/2026-nvidia-inside-halos-robotics.html.md), [NVIDIA Halos for Robotics](https://silentzero.ooo/wiki/systems/nvidia-halos.html.md)).
- **seL4 has proofs and no certificate named.** The seL4 Foundation argues that its proofs go beyond what Common Criteria EAL 7 and ISO 26262 ASIL-D require and fit DO-178C Level A evidence. Its page names no certificate or certified product and does not mention IEC 61508. It says Isabelle/HOL has, to its knowledge, not been qualified for DO-178C ([seL4 Foundation: seL4 proofs and certification](https://silentzero.ooo/wiki/sources/nd-sel4-proofs-certification.html.md), [seL4](https://silentzero.ooo/wiki/systems/sel4.html.md)).
- **A limit on proofs about the world.** An essay argues that proofs about AI systems in the physical world will stay approximate; it expects formal verification to help through proofs about approximate models ([limitations on formal verification for AI safety](https://silentzero.ooo/wiki/sources/2024-dickson-limitations-formal-verification.html.md)).

- **EU law sets a third-party assessment for learned safety functions.** Regulation 2023/1230 puts safety components, and embedded systems, "with fully or partially self-evolving behaviour using machine learning approaches ensuring safety functions" into Annex I Part A, where a recital calls for a third-party assessment; it says those provisions should not apply to software "incapable of learning or evolving". It also asks that control systems resist reasonably foreseeable malicious attempts and not allow the machine or its operators to change safety limits, even while learning, where that could lead to a hazard. The text read does not say how a proof counts as evidence ([Regulation 2023/1230 on machinery](https://silentzero.ooo/wiki/sources/2023-eu-machinery-regulation-2023-1230.html.md), recitals 54 and 55, Annex III 1.2.1).
- **The robot standard was revised in 2025.** A certification body's summary says ISO 10218-1 and -2:2025 list safety functions with performance levels per EN ISO 13849, add robot classes, absorb ISO/TS 15066 and add cybersecurity requirements; the standard itself was not read ([ISO 10218:2025](https://silentzero.ooo/wiki/sources/2025-iso-iso-10218-2025.html.md)).
- **A robot middleware was certified by cutting it down.** A vendor's fork of [ROS 2](https://silentzero.ooo/wiki/systems/ros.html.md) was certified to ISO 26262 ASIL D as a safety element out of context: 24 packages, ROS 2's and the vendor's own, a reduced feature set, static memory, no blocking calls, about 3,000 added tests for full MC/DC coverage and close to 100 safety artefacts, by the vendor's account ([how Apex.AI certified ROS 2](https://silentzero.ooo/wiki/sources/2021-pangercic-apex-ros2-iso26262.html.md)).
- **An open Linux effort aims at certification.** The Linux Foundation's ELISA project says it wants to give companies shared elements, processes and tools to develop and certify Linux-based safety systems; its February 2026 release names no standard and no certified result ([NVIDIA joins as a premier member](https://silentzero.ooo/wiki/sources/2026-elisa-enabling-linux-safety.html.md), [ELISA](https://silentzero.ooo/wiki/systems/elisa.html.md)).

## Related

[Functional correctness](https://silentzero.ooo/wiki/concepts/functional-correctness.html.md), [Mixed criticality](https://silentzero.ooo/wiki/concepts/mixed-criticality.html.md), [The safety path](https://silentzero.ooo/wiki/design/safety-path.html.md), [NVIDIA Halos for Robotics](https://silentzero.ooo/wiki/systems/nvidia-halos.html.md), [PikeOS](https://silentzero.ooo/wiki/systems/pikeos.html.md), [QNX](https://silentzero.ooo/wiki/systems/qnx.html.md), [ELISA](https://silentzero.ooo/wiki/systems/elisa.html.md).

## Open questions

- Whether a fixed, trained policy that does not learn on the robot counts as "self-evolving" in the sense of the regulation; the text read gives no definition.
- How a proof becomes evidence that a certification body accepts for a robot: the seL4 page argues the strength of the proofs standard by standard but states no accepted case for IEC 61508 or ISO 13849.
- Whether any seL4-based product holds a safety certificate; none appears in the wiki's sources.
- How a small open-source project would carry a certificate; none of the sources discusses it.

## Sources

- [Halos for Robotics, the announcement](https://silentzero.ooo/wiki/sources/2026-nvidia-announces-halos-robotics.html.md)
- [how Apex.AI certified ROS 2](https://silentzero.ooo/wiki/sources/2021-pangercic-apex-ros2-iso26262.html.md)
- [Inside Halos for Robotics](https://silentzero.ooo/wiki/sources/2026-nvidia-inside-halos-robotics.html.md)
- [ISO 10218:2025](https://silentzero.ooo/wiki/sources/2025-iso-iso-10218-2025.html.md)
- [limitations on formal verification for AI safety](https://silentzero.ooo/wiki/sources/2024-dickson-limitations-formal-verification.html.md)
- [NVIDIA joins as a premier member](https://silentzero.ooo/wiki/sources/2026-elisa-enabling-linux-safety.html.md)
- [Regulation 2023/1230 on machinery](https://silentzero.ooo/wiki/sources/2023-eu-machinery-regulation-2023-1230.html.md)
- [seL4 Foundation: seL4 proofs and certification](https://silentzero.ooo/wiki/sources/nd-sel4-proofs-certification.html.md)
- [SYSGO: PikeOS safety certification](https://silentzero.ooo/wiki/sources/nd-sysgo-safety-certification.html.md)

## Related pages

- [The safety path](https://silentzero.ooo/wiki/design/safety-path.html.md)
- [Functional correctness](https://silentzero.ooo/wiki/concepts/functional-correctness.html.md)
- [Mixed criticality](https://silentzero.ooo/wiki/concepts/mixed-criticality.html.md)
- [ELISA](https://silentzero.ooo/wiki/systems/elisa.html.md)
- [Isabelle](https://silentzero.ooo/wiki/systems/isabelle.html.md)
- [NVIDIA Halos for Robotics](https://silentzero.ooo/wiki/systems/nvidia-halos.html.md)
- [PikeOS](https://silentzero.ooo/wiki/systems/pikeos.html.md)
- [QNX](https://silentzero.ooo/wiki/systems/qnx.html.md)
- [ROS and ROS 2](https://silentzero.ooo/wiki/systems/ros.html.md)
- [seL4](https://silentzero.ooo/wiki/systems/sel4.html.md)
- [SYSGO: PikeOS for robotics and humanoids](https://silentzero.ooo/wiki/sources/nd-sysgo-robotics-humanoids.html.md)
