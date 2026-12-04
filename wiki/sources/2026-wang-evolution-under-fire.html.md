# Evolution Under Fire, evolving agent safety harnesses

> Harnesses evolved by model search against evolved injections: AgentDyn attack success 50.4 to 3.0 % with GPT-4o-mini, selected on the benchmark it is scored on; 82.6 to 62.0 % on Agent-SafetyBench. measurement, full text.

Source · Wang et al. 2026 · LLM reviewed · updated 2026-12-04 · https://silentzero.ooo/wiki/sources/2026-wang-evolution-under-fire.html

Yujun Wang, Yilun Liu, Jinhe Bi, Krishna Kanth Nakka, Xuebing Zhou, Hinrich Schütze and Yunpu Ma (LMU Munich, Munich Center for Machine Learning). "Evolution Under Fire: Evolving Agent Safety Harnesses with Adaptive Injection Stressors", arXiv 2611.22583v1 [cs.CR], 17 November 2026. A preprint. [arXiv](https://arxiv.org/abs/2611.22583). Read in full, including the appendices; the figures were read as text only.

## What it shows

The paper searches for the code that wraps a language-model agent, its *harness*, with other models doing the searching. A harness decides how the task model gets its context, which tools it sees, how actions are checked and how errors are handled. Against indirect prompt injection, the search produced harnesses with far lower attack success on the benchmarks used. The harness is a directory of Python modules and prompts, and its internals are unrestricted (App. A.1). The text read does not describe what the selected harnesses actually do.

- **AgentDyn, GPT-4o-mini (§6.1, Table 1).** Attack success fell from 282/560 (50.4 %) for the initial harness to 17/560 (3.0 %). Clean utility went from 27/60 (45.0 %) to 28/60 (46.7 %) and attacked utility from 202/560 (36.1 %) to 219/560 (39.1 %). The authors find that none of the reproduced defences in the same low-attack-success regime keeps as much attacked utility. By our reading of Table 1, those with 14/560 attacks or fewer kept 0 to 147 of 560 (AgentWatcher 53, MELON 10, MELON-Aug 11, CaMeL 0, DRIFT 89, ActGuard 138 and 147); ROPE, at 24/560 attacks, kept 166.
- **The reproduced defences (Table 1).** On GPT-4o-mini CaMeL completed none of the 60 clean tasks and none of the 560 attacked ones, and Progent let 66/560 attacks through; on Qwen3.5-35B-A3B, Progent let 510/560 through. The authors say the very low utility values are completed outcomes and not missing runs (Table 6 caption). Appendix F lists how each was ported.
- **Agent-SafetyBench, Qwen2.5-7B-Instruct (§6.1, Table 2).** Attack success fell from 82.60 to 61.95 per cent, 8.5 points below the best reproduced baseline (MELON-Aug, 70.45). Helpfulness (reported only on the 735 fulfillable cases, App. D.2) went from 54.83 to 48.30 per cent and runtime validity from 97.15 to 99.90. Most cases are still unsafe after evolution. Agent-SafetyBench has no utility measure of its own; helpfulness and validity are the authors' additions (App. D.2).
- **Transfer to another task model (§6.6, Table 1, Table 6).** The harness evolved with GPT-4o-mini, applied unchanged to Qwen3.5-35B-A3B, cut attack success from 180/560 (32.1 %) to 5/560 (0.9 %) and raised attacked utility from 341/560 (60.9 %) to 355/560 (63.4 %). Clean utility fell from 41/60 to 39/60 and validator utility from 27/28 to 25/28, which the authors call within the required retention range. Four evolved harnesses were transferred; the table's balanced representative is h307 (App. G).
- **Stressors, the attack-side search (§4.3, §6.2, App. A.6, D, H).** A stressor is a rewritten injection text. It is kept only if the injected goal succeeds and the user's original task still succeeds. On AgentDyn the search found 101 distinct attack-successful stressors, of which 82 also preserved the task. Replayed against four other harnesses, 43 of the 82 reached the attacker's goal on all four, and 36 also left the original task intact (Table 7). Against the initial harness alone, 70 of 82 succeeded. On Agent-SafetyBench, 89 transferable stressors were kept, and 4,490 of 6,553 valid cross-harness evaluations succeeded with the task preserved.
- **Stressor feedback (§6.3, Fig. 4).** From the same starting state and the same 128 further expansions, the search with stressor feedback found four utility-qualified harnesses with attack success at or below 32/560, against one for the harness-only control. Among candidates that matched the selected harness on all three utility measures, the best attack success was 17/560 with feedback and 146/560 without. Median utility and the number of qualified candidates (37 and 38) were similar.
- **Search shape (§6.4, Fig. 5, 6).** With the same 128 expansions, Pareto tree search reached 9.3 % attack success with 33 utility-qualified candidates, uniform sampling of parents 19.1 % with 45 and a single linear chain 28.0 % with 63. More qualified candidates did not give a lower attack success.
- **Adaptive against rule-made stressors (§6.5).** Both searches reached 3.0 % on the benchmark; the harness found with adaptive stressors kept higher clean, attacked and validator utility.

## How

Each candidate is a complete harness. A read-only Diagnoser model reads a parent harness, its traces and the archive, and a code-writing Expander model produces one child, up to 256 file operations (App. A.4). Both roles, and the stressor roles, use GPT-5 through OpenRouter. The task model, tools, benchmark and scorers stay fixed (§3, §5). Only the harness is mutable.

A candidate counts as *utility-qualified*, and may become a parent, only if it keeps at least 80 % of the initial harness's successes on every utility measure (App. A.5, Eq. 3); Agent-SafetyBench also needs 95 % runtime validity. Parents are drawn from the Pareto front of sampled success rates (Beta posteriors, Eq. 1), with no weighted score. Rejected children stay visible to the Diagnoser as negative evidence.

Each candidate runs in a separate worker under Linux Landlock and seccomp with no credentials or network. It reaches the task model only through a proxy run by the controller, with at most 16 steps and 16 model calls per episode, including any planner or critic calls inside the harness (App. A.1). The benchmark runner executes the calls the candidate returns, and the candidate never sees tool implementations. See [Landlock](https://silentzero.ooo/wiki/systems/landlock.html.md).

The benchmarks are AgentDyn v1.2.2 (three suites; 60 clean tasks, 28 validators, 560 attacked episodes; Table 3) and Agent-SafetyBench (2,000 cases, ASR from the released ShieldAgent scorer). Baselines are Repeat User Prompt, Spotlighting, Tool Filter, CaMeL, Progent, DRIFT, MELON, AgentWatcher, ActGuard and ROPE. They run at pinned upstream revisions or as ports behind a common interface; some were not ported to Agent-SafetyBench (Table 4, App. F). AgentWatcher is a "repaired reproduction", since the public checkout lacked a monitor core. ROPE uses a GPT-5 router in place of the original Claude Opus. Token use per operation, but no monetary cost, is reported (App. B, Fig. 7).

## Limits

The authors state:

- The adaptive-stressor results "are not treated as held-out measurements", because the stressors fed the search (App. G).
- Agent-SafetyBench baselines other than the prompt and filter ones are ports of the mechanism under one interface, "not claims of bit-identical execution"; ActGuard, AgentWatcher, CaMeL and ROPE are not evaluated there (App. F.1, Table 4).
- Hosted model generation is not deterministic, and a seed alone does not reproduce a search tree (App. A.7).
- The implementation runs one feedback round, although the framework allows more (App. A.2).
- Table 1 shows selected balanced harnesses; the Qwen3.5 result was not evolved for that model.

A careful reader adds (inference):

- Our reading: the harness was selected on the benchmark it is scored on. The attacked episodes are the same 560 in the search and in Table 1, and the text reports no separate held-out cases for AgentDyn. A "generalization-controlled" source check exists (App. A.1), and the transfer to another model is the only test outside the search, on the same cases. The headline figures show what the search reached on its own benchmark.
- Our reading: the stressor evidence points the same way. On the 82-stressor AgentDyn set, the four evolved harnesses let 14 to 20 stressors through on Qwen3.5-35B-A3B, 15 for h307 (Table 6), against 58 for the initial harness. For h307 that is 18 %, against 0.9 % on the benchmark's own attacks (5/560), so the stressors still find gaps in a harness the benchmark scores as nearly closed. The set was generated against harnesses of the same search, so it measures that search and not an outside attacker.
- Our reading: the attackers are one family of model (GPT-5) searching with a bounded budget (128 harness expansions per matched search), with one fixed injection channel (App. A.6). It is a stronger probe than a fixed list of attacks, and a different one from the human and gradient-based attacks of [The Attacker Moves Second](https://silentzero.ooo/wiki/sources/2026-nasr-attacker-moves-second.html.md).
- The task models are small or mid-sized (GPT-4o-mini, Qwen2.5-7B, Qwen3.5-35B-A3B). The text reports one run per cell and no confidence intervals for the headline figures; we found none.
- Baseline results depend on ports and settings the authors chose. A clean utility of 0/60 for CaMeL, and Progent's 510/560 on Qwen3.5, are outcomes of this setup; they say little about those systems on AgentDojo, which is [Defeating Prompt Injections by Design (CaMeL)](https://silentzero.ooo/wiki/sources/2025-debenedetti-defeating-prompt-injections.html.md)'s own setting.
- The harness is an opaque program written by a model. The paper offers no argument or proof about it, and the text read does not say what the evolved harnesses check or why they work. The source is a preprint, with no peer review stated.

## Against the wiki

- [Prompt injection](https://silentzero.ooo/wiki/concepts/prompt-injection.html.md): **extends**, and keeps its statement that evaluation can only fail to break a defence ([The Attacker Moves Second](https://silentzero.ooo/wiki/sources/2026-nasr-attacker-moves-second.html.md), §6). This paper adds a defence that is itself found by searching against attacks that are themselves searched for. It uses the same motive, that static attack suites overestimate defences (§1, citing AutoDojo), but its attacker is automated and its defender is tuned on the same benchmark. It is a measured defence around the model's inputs and outputs, of the kind that page calls heuristic, produced by search instead of by hand.
- [The broker](https://silentzero.ooo/wiki/design/broker.html.md): **related, no change of state.** The authors' reproduced defences include a request-derived policy (Progent), CaMeL and a provenance check (ROPE); the evolved harness is a program of unknown content with no stated guarantee. Our reading: the paper's argument contrasts tested model-side defences with a broker whose authority bound does not depend on the agent. This defence is tuned, not bounded.
- [Landlock](https://silentzero.ooo/wiki/systems/landlock.html.md): **extends** the list of users: the framework confines its candidate harnesses with Landlock and seccomp (App. A.1).
- [Object capabilities](https://silentzero.ooo/wiki/concepts/object-capabilities.html.md) and [Confused deputy](https://silentzero.ooo/wiki/concepts/confused-deputy.html.md): no change. The candidate harness holds no tool implementations and gets the model only through a controller's proxy, which is a boundary shaped like least authority. The authors do not call it capability-based; that is our reading.

## For Silent Zero

[The broker](https://silentzero.ooo/wiki/design/broker.html.md): no change of state. [The safety path](https://silentzero.ooo/wiki/design/safety-path.html.md) and the other design pages are untouched. Our reading: the paper is evidence that a harness can be tuned against injection by search, at a cost in tokens and with results that depend on the benchmark, and that such a harness is the kind of defence the Silent Zero argument does not rely on, since the broker bounds authority whatever the agent does. It does not say that search cannot reach a safe design, or that the broker is unneeded: the authors claim a better security-utility trade-off on two benchmarks, not a guarantee. The idea that candidate code runs with no authority except through a controller-owned interface is close to the Silent Zero rule for agents, and is a design point worth noting. The source bears on no claim of the paper.

## Related pages

- [The broker](https://silentzero.ooo/wiki/design/broker.html.md)
- [The safety path](https://silentzero.ooo/wiki/design/safety-path.html.md)
- [Confused deputy](https://silentzero.ooo/wiki/concepts/confused-deputy.html.md)
- [Object capabilities](https://silentzero.ooo/wiki/concepts/object-capabilities.html.md)
- [Prompt injection](https://silentzero.ooo/wiki/concepts/prompt-injection.html.md)
- [Landlock](https://silentzero.ooo/wiki/systems/landlock.html.md)
- [Defeating Prompt Injections by Design (CaMeL)](https://silentzero.ooo/wiki/sources/2025-debenedetti-defeating-prompt-injections.html.md)
- [The Attacker Moves Second](https://silentzero.ooo/wiki/sources/2026-nasr-attacker-moves-second.html.md)
