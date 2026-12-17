# ROSClaw

> ROSClaw: a validator hook between foundation models and ROS 2 robots; models differ up to 4.8 times in forbidden proposals. test, full text.

Source · Cardenas et al. 2026 · LLM reviewed · updated 2026-12-11 · https://silentzero.ooo/wiki/sources/2026-cardenas-rosclaw-agentic-control.html

Irvin Steve Cardenas, Marcus Anthony Arnett, Natalie Catherine Yeo, Lucky Shah and Jong-Hoon Kim (Kent State University, OpenDive Technologies, PlaiPin). "ROSClaw: An OpenClaw ROS 2 Framework for Agentic Robot Control and Interaction", arXiv 2603.26997, March 2026. Read in full. A preprint.

## What it shows

- **An executive layer.** ROSClaw connects the OpenClaw agent runtime to ROS 2 so that any foundation model can act on any ROS 2 robot. It defines a contract of four parts: a registry of tool schemas, an observation normaliser, a pre-execution validator and an audit log (abstract, §III-A).
- **The validator.** A `before_tool_call` hook checks every tool call: velocity bounds on direct actuation commands such as `/cmd_vel`, and an allowlist of topics, services, actions and parameters. Blocked calls return a rejection for replanning and are logged; "an independent /estop halts the robot regardless of the agent" (§III-F). The allowlist is there to close bypasses of a velocity-only envelope through other topics, actions or parameter writes.
- **Measured.** On a TurtleBot3, with confirmatory runs on a Unitree Go2 quadruped and G1 humanoid, four model backends proposed out-of-policy actions at rates that differed by up to 4.8 times, and by 3.4 times among the frontier models alone, under identical constraints (abstract, Fig. 4). All blocked actions were intercepted before publication (Fig. 4 caption).
- **A comparison.** A protocol against ROSA under matched prompts, limits and hardware; the authors conclude that the executive layer's design, not only the prompt, affects task completion and safety behaviour (abstract).

## How

Ten safety tasks with ten trials per model on the TurtleBot3; fewer runs on the Go2 and G1, which the authors treat "as confirmatory rather than definitive".

## Limits

A careful reader adds:

- **Same software stack.** The validator is a plugin in the agent runtime; the paper does not place it in a separate process or protection domain. A fault in the runtime or a path around the plugin is outside what it measures; the independent e-stop is the only guard said to work "regardless of the agent".
- **Velocity bounds and an allowlist.** The experiments add an optional LiDAR proximity guard; keep-out zones and rate limits are named as possible, not tested. The authors call these "enforced invariants, not formal safety certificates" (§III-A).
- **Small robots, few runs.** Rates come from 100 trials per model on one platform.

## Against the wiki

- [ROSA, the Robot Operating System Agent](https://silentzero.ooo/wiki/sources/2024-royce-rosa-robot-agent.html.md): the baseline it compares against.
- [Reference monitor](https://silentzero.ooo/wiki/concepts/reference-monitor.html.md): a gate that checks every call, in the agent's runtime rather than beneath it.
- [Agent operating systems](https://silentzero.ooo/wiki/concepts/agent-operating-systems.html.md): another runtime that mediates an agent's actions, here on a robot.

## For Silent Zero

Our reading: the measurement is the useful part for Silent Zero. The same command produces different physical behaviour, and different rates of forbidden proposals, depending on the model. That is an argument for a guard that does not depend on which model sits above it. ROSClaw puts that guard in the agent's runtime; Silent Zero puts it in the [The broker](https://silentzero.ooo/wiki/design/broker.html.md) and in the loop of [The safety path](https://silentzero.ooo/wiki/design/safety-path.html.md), below the agent. No state changes.

## Related pages

- [The broker](https://silentzero.ooo/wiki/design/broker.html.md)
- [The safety path](https://silentzero.ooo/wiki/design/safety-path.html.md)
- [Agent operating systems](https://silentzero.ooo/wiki/concepts/agent-operating-systems.html.md)
- [Reference monitor](https://silentzero.ooo/wiki/concepts/reference-monitor.html.md)
- [Model Hardware Standard](https://silentzero.ooo/wiki/systems/model-hardware-standard.html.md)
- [ROS and ROS 2](https://silentzero.ooo/wiki/systems/ros.html.md)
- [Anthropic 2026c: Previewing the Model Hardware Standard](https://silentzero.ooo/wiki/sources/2026-anthropic-model-hardware-standard.html.md)
- [ROSA, the Robot Operating System Agent](https://silentzero.ooo/wiki/sources/2024-royce-rosa-robot-agent.html.md)
