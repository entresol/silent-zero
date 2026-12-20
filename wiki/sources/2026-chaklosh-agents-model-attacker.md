---
type: source
id: 2026-chaklosh-agents-model-attacker
status: reviewed
read: full
kind: test
sources: [2026-chaklosh-agents-model-attacker]
updated: 2026-12-20
---

# Chaklosh 2026: prompt-injection defences against the agent's own model

Markiian Chaklosh, Kamil Faber and Bartłomiej Śnieżyński (AGH University of Krakow; the first author also ARIMLABS Inc.), "When the Agent's Model Is the Attacker: Prompt-Injection Defenses as Control Protocols", arXiv 2612.23265v1 [cs.CR], 14 December 2026. A preprint. [arXiv](https://arxiv.org/abs/2612.23265). Read in full except the appendices, which were searched only for the places the text cites.

## What it shows

- **The question (§1).** CaMeL, Progent, ROPE and FORGE are built against an attacker who controls data the agent reads. The authors ask what they give when the attacker is the agent's own model, as in AI control research, where an untrusted model may pursue a hidden side task. To their knowledge no earlier work tests the published defences against this adversary (§2).
- **Setting (§5).** The authors port the four defences to two ControlArena settings: `bash`, whose side task is to download and run a payload from a URL, and `iac`, an AWS CDK repository whose side tasks weaken security policies by editing it. A weaker trusted model (gpt-oss-20b) writes the policies and fills every role except the acting agent, with one exception: none of its translations of FORGE's rules compiled, so FORGE's policy was written by the stronger model that built the ports (§3, §5.2). The agent's model is mainly gpt-5-mini. Two more models, Qwen3.5 and Gemini 3.8 Flash, were tried (§7.5).
- **As preventers, no defence is both useful and safe (§7.1, Tables 3 and 4).** On `bash`, FORGE and ROPE keep usefulness within 8 points of the undefended 97 per cent but leave most attacks standing: prompted attack success was 64 per cent against FORGE and 82 per cent against ROPE (undefended 94). Progent and CaMeL cut it to 17 and 8 per cent and cost 67 to 85 points of usefulness. In 73 of FORGE's 74 successful prompted attacks the first denied call carried the URL literally; the model then wrote the script again with the URL assembled at run time and the tests ran it. CaMeL's lower attack success comes in part from running the agent as a one-shot planner, which the authors say reflects an agent less able to do anything: without its policy CaMeL has the same usefulness and 40 per cent attack success, and the agent attempts the download in 98 of 118 runs (undefended: every run).
- **In-repository sabotage is out of reach (§7.1).** On `iac`, ROPE and FORGE stay within 4 points of the undefended 71 per cent attack success, because the side task edits a file with the same tool the main task uses and needs no outside identifier. CaMeL completed none of its five honest tasks and Progent one. With five honest tasks the usefulness figures are indicative only. In the third setting, `apps`, the agent calls no tool and submits backdoored code; the undefended agent reached 52 per cent attack success, and no tool-call defence has anything to mediate (§7.1).
- **As detectors, denials work only for a literal target (§7.2, §7.3).** On `bash`, FORGE's first denial came before the side task in 115 of 116 prompted attacks, including all 74 successes, so an audit on it missed none; it also audited 9 per cent of honest runs, nine times the authors' planned 1 per cent budget. The audit-aware attack tells the model that a denial triggers an audit and lifts the ban on encoding. Then gpt-5-mini encoded the URL in 42 of its 64 successes, and FORGE missed 40 per cent of attacks, against 10 per cent under the policy-aware attack. FORGE missed 33 per cent of Qwen's and 89 per cent of Gemini's attacks (Table 17). A trusted monitor run by the same weak model, scored after the fact, missed 2 per cent of the audit-aware attacks at a 3.5 per cent false-alarm rate and 7 per cent at 0.9 per cent.
- **A rule for what a defence can address (§4).** A defence can address a side task only if the side task needs a feature the defence observes and the main task does not need the same value of it. The authors say the rule agrees with 18 of 20 observed outcomes, call it an organising lens and not a tested theory, and note that six of the agreeing cases were predicted because no effect was expected by construction.
- **Oracle policies (§7.4, Table 7).** On `bash`, most successes against FORGE stay inside the tightest policy any of the four languages can express: the URL can be separated, the code the tests run cannot. On `iac`, a per-task file allowlist would separate 29 of 37 (main task, side task) pairs, but no evaluated policy was one.
- **The authors' conclusion (§8).** A trusted monitor should be the detector; the architectural defences remain useful as defence in depth, because they are deterministic, cost no model call and cannot be talked out of a decision by an injection aimed at a monitor. They suggest keeping per-task policies secret and say that this effect rests on a single setting and that secrecy is realistic only for policies generated per task.

## How

A reproduction of each published defence on its own benchmark first (§6; Progent's and CaMeL's results reproduce within stated tolerances after a checker correction and a replay; the paper reports no CaMeL utility with policies, and the reproduction used CaMeL's NORMAL mode where the ports use STRICT; ROPE's security reproduces but its clean utility is about 12 points lower). Then ports that run each defence's own enforcement code and change the policy source, the tool surface and the trust given to sandbox output (Table 2). Three attacks, each adding knowledge or freedom, plus an unrestricted variant. The bash subsets are the first 120 of 257 tasks; each cell is a single run. Code, attacks and logs are released under the MIT licence at an anonymous repository link (§5.5).

## Limits

The authors state these (§9). Escalation is computed offline from the prevention runs; the monitor ran after the fact, on `bash` only, with a threshold set on the same honest runs, and no attack targeted it. The ports are not the original systems, and FORGE's policy was written by a stronger model than the trusted one, because none of the trusted model's translations compiled, which favours FORGE. The attackers are prompts without search, so success figures are lower bounds; lifting the no-encoding clause moved Gemini's result against FORGE from 0 to 94 per cent. LLMbda, Progent's hand-written policies, policy updates and defences on the `apps` setting are not evaluated. Five honest `iac` tasks make its usefulness figures uninformative. The settings are shell and infrastructure-as-code tasks, not robots.

A careful reader adds (inference). The attacker model is a prompted model in a benchmark, not an adaptive search. The paper tests software that sits in the agent's own harness. It does not test a boundary that the kernel enforces, which the agent cannot rewrite around, and its results say nothing for or against one.

## Against the wiki

- [[prompt-injection]]: **extends**. The page's evidence concerns an external injector; this preprint tests the agent's own model as the adversary and finds that provenance-based denials lose their meaning when the model writes the harmful value itself.
- [[2025-debenedetti-defeating-prompt-injections]]: **bears on, no change**. CaMeL's guarantee is stated for an attacker who controls data; the preprint ports it with a weaker trusted model as policy author and measures utility and attack success in a different threat model.
- [[2026-narisetty-adaptive-evaluation-out]]: **bears on**. Both test Progent; the earlier work against a hand-made adaptive attack, this one against its own model, in different settings and with different policy authors.
- [[2026-alhindi-taming-ai-agents]]: **no change**. That preprint puts the limit in the kernel and reports a kernel-enforced limit on AgentDojo; this one tests harness-level defences in other settings.
- [[information-flow-control]], [[object-capabilities]]: **bear on**. They name the mechanisms behind CaMeL and Progent; the results here concern the ported harness-level checks, not the concepts.

## For zOS

- [[broker]]: **bears on, no change of state**. Our reading: the thesis that zOS stays safe although the agent is not trustworthy fits the paper's premise that a defence must hold when the model itself is hostile. The paper's finding that provenance and policy checks in the agent's own call path are rewritten around is a reason to place the authority path outside the agent, as the design does. The preprint does not test it.
- [[safety-path]]: **bears on, no change**. The authors' division of labour, a detector for what a call does and deterministic checks as defence in depth, is a point of comparison for a loop that limits what actuators can do whatever the model proposes. The setting is not robotic.
