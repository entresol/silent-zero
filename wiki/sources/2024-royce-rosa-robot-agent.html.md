# ROSA, the Robot Operating System Agent

> ROSA, NASA JPL: an LLM agent that operates ROS robots, with blacklists and validation in its own runtime. design, full text.

Source · Royce et al. 2024 · LLM reviewed · updated 2026-12-11 · https://silentzero.ooo/wiki/sources/2024-royce-rosa-robot-agent.html

Rob Royce, Marcel Kaufmann, Jonathan Becktor, Sangwoo Moon, Kalind Carpenter, Kai Pak, Amanda Towler, Rohan Thakker and Shehryar Khattak (NASA Jet Propulsion Laboratory). "Enabling Novel Mission Operations and Interactions with ROSA: The Robot Operating System Agent", arXiv 2410.06472, version 2 of February 2025, for IEEE Aerospace 2025 (venue from the pool). Read in full. Code: `nasa-jpl/rosa` on GitHub.

## What it shows

- **An agent at the ROS interface.** ROSA is a ReAct agent built on LangChain that lets operators query and command ROS 1 and ROS 2 robots in natural language, through tools that list and inspect nodes, topics, services and parameters, and through robot-specific tools (abstract, architecture sections).
- **Its safety mechanisms.** Parameter validation and "constraint enforcement" (abstract); a blacklist parameter that hides nodes, topics or services from the agent, injected into every tool by a decorator; prompts that describe the robot's identity, environment and constraints; and, in an example dialogue, the agent asking the operator to confirm a motion. Out of the box ROSA ships only observation ("downlink") tools; actuation is left to developers. The authors say ROSA-based systems "can (and should)" be integrated with external e-stops, and that command multiplexers or hardware interlocks can halt all high-level commands; they recommend these and do not enforce them (safety discussion).
- **Demonstrations.** Mock-up operations in JPL's Mars Yard, a laboratory and a simulation, with three robots, among them a Spot quadruped.
- **Risks the authors name.** "There is no absolute technical barrier to misuse" if an operator writes modules that issue harmful commands, and ROSA alone "cannot guarantee" safety without sensing and hardware safety features. Language models give hallucinated answers, a risk amplified in high-stakes operations; mitigations such as human verification and rule-based filters "can reduce but not entirely eliminate these risks"; the difficulty of explaining LLM decisions "can complicate system certification and operator trust".

## How

A software design with demonstrations; no quantitative evaluation of safety.

## Limits

The authors' own caution is quoted above, including that the guards sit in the agent. A careful reader adds:

- **The guard is inside the agent.** Blacklists and validation run in the agent's own Python process and prompts. Anything below the agent is left to the integrator, recommended and not enforced.
- **A blacklist is a deny list.** What is not listed is reachable.

## Against the wiki

- [Agent operating systems](https://silentzero.ooo/wiki/concepts/agent-operating-systems.html.md), [Reference monitor](https://silentzero.ooo/wiki/concepts/reference-monitor.html.md): an example of an agent whose checks run in its own runtime rather than in a separate monitor.
- [ROS and ROS 2](https://silentzero.ooo/wiki/systems/ros.html.md): ROS as the interface through which LLM agents reach robots.

## For Silent Zero

Our reading: ROSA is the case the paper is about, a language model acting on a robot through its middleware, with guards written into the agent's own software. In Silent Zero that authority would come from the [The broker](https://silentzero.ooo/wiki/design/broker.html.md) and stop at the loop of [The safety path](https://silentzero.ooo/wiki/design/safety-path.html.md). No state changes.

## Related pages

- [The broker](https://silentzero.ooo/wiki/design/broker.html.md)
- [The safety path](https://silentzero.ooo/wiki/design/safety-path.html.md)
- [Agent operating systems](https://silentzero.ooo/wiki/concepts/agent-operating-systems.html.md)
- [Reference monitor](https://silentzero.ooo/wiki/concepts/reference-monitor.html.md)
- [Model Hardware Standard](https://silentzero.ooo/wiki/systems/model-hardware-standard.html.md)
- [ROS and ROS 2](https://silentzero.ooo/wiki/systems/ros.html.md)
- [Anthropic 2026c: Previewing the Model Hardware Standard](https://silentzero.ooo/wiki/sources/2026-anthropic-model-hardware-standard.html.md)
- [ROSClaw](https://silentzero.ooo/wiki/sources/2026-cardenas-rosclaw-agentic-control.html.md)
