# the irreversibility budget

> A cumulative account of irreversible exposure, charged below the agents; fleets overdraw by up to 48 times without it; simulation, mispricing and liveness costs. design, full text.

Source · Mohammadi and Bindschaedler 2026 · LLM reviewed · updated 2026-12-08 · https://silentzero.ooo/wiki/sources/2026-mohammadi-irreversibility-budget.html

Bardia Mohammadi and Laurent Bindschaedler (Max Planck Institute for Software Systems). "The Irreversibility Budget: Fleet-Level Risk Accounting and Admission Control for Agent Operating Systems", Agentic OS Workshop, Prague, 29 September 2026 (the PDF's file name places it at SOSP 2026); also on arXiv as 2609.00275v1 [cs.AI], 31 August 2026. [PDF](https://os-for-agent.github.io/papers/AgenticOS_SOSP_2026_paper_30.pdf), [arXiv](https://arxiv.org/abs/2609.00275). Read in full from the arXiv text (§1 to §8). The authors release the simulator and the trace analysis (github.com/mpi-dsg/irreversibility-budget).

## What it shows

- **The problem.** Controls check one effect at a time, so "a fleet of individually authorized agents can overdraw its principal's risk under a shared trigger while every local gate stays correct". The example is fifty procurement agents that each stay under their own cap and together commit a position nobody approved (§2).
- **The proposal.** An "irreversibility budget": a cumulative account of residual value at risk that a trusted runtime keeps for each principal (an agent, a workflow, a tenant). The runtime charges each effect the loss expected to survive recovery, at a confidence level (the 0.95 quantile in the study), and denies the next effect when the balance would exceed the budget (§3). Charges come from tool specifications and a trusted pricing service, "never from the model"; a registry assigns the effect type itself, and an effect it cannot identify is charged at the most expensive matching class (§4).
- **The mechanism (§4, Algorithm 1).** Reserve, confirm and cancel calls on ledgers up the path from agent to workflow to tenant keep a fleet from double-spending; the reservation is atomic across the path. A rising "risk pressure" tightens admission, and an escalation to a rate-limited authority mints a separate, audited exception allocation instead of raising the budget.
- **The guarantee (§4, "The contract").** The ledger prevents overdraft in declared charge units, under four assumptions: authenticated principals, strongly consistent budget authorities, idempotent reservations and charges from trusted specifications. It gives no bound on realised loss under stale prices, correlations missing from the charge model, malicious type declarations or misattributed workflows.
- **Composition (§5.1, §5.2).** In a simulation of 50 agents over 1,000 ticks, with a per-call cap of $50k and a tolerance of $250k, local gates overdraw in all 300 runs, at 2.4 times the tolerance on average; the budget, with every effect correctly charged, overdraws in none (a 95 per cent upper bound of 1.3 per cent). The overdraw grows with the fleet: 9.7 times at 200 agents and 48 times at 1,000. A fragmentation attack that splits a $1.5M transfer reaches 3.9 times the tolerance under local gates; the ledger admits $459k of it. A circuit breaker that reads loss after the fact ends at 1.03 times with instant observation and 2.2 times at a fifty-tick lag.
- **Liveness (§5.3).** A budget equal to the tolerance passes all routine pre-burst traffic and admits 14 per cent of the correlated burst; after the window's budget is spent, later traffic starves until replenishment. A budget of twice the tolerance overdraws in up to 33 per cent of runs. Per-workflow sub-budgets lift an innocent sibling's throughput from 48 to 89 per cent.
- **Mispricing (§5.4).** Charges set to half the true value overdraw in 32 per cent of runs, while charges that are too high only throttle. Declaring colluding transfers as refundable reopens the cap to $1.0M and overdraws in 77 per cent of runs. A shared trigger that cuts recovery from 0.75 to 0.25 makes additive charging overdraw in 59 per cent of runs; repricing at the burst quantile helps only if detection is almost instant (a five-tick lag still overdraws in 39 per cent).
- **Utility and scope (§5.4, §5.5, §3).** With correct charges, the typed ledger executes 1.8 times the value of a face-value cap and 1.7 times that of the strongest pooled cap, shrinking to 1.2 times as effect classes converge. A study of 38,452 public agent trajectories (τ-bench and AgentDojo) is the authors' support for the shared-trigger assumption (RQ5; its detail was not checked against the figures here). Budgets are windowed and replenished (§3); paced re-authorization restores post-burst liveness to 93 per cent with $75k of audited extra exposure (Table 3).
- **Cost (§5).** A reserve-then-confirm over a three-level path takes 2.6 microseconds at the median, in memory, on one host, without persistence, replication or crash recovery.

## How

A design with a discrete-event simulation of the procurement fleet, a study of public agent traces and a ledger microbenchmark; the authors call it "a controlled feasibility study rather than a deployed agent OS" (§5). Effects, recovery fractions and the trigger are the authors' model, and the charges are constructed, not learned.

## Limits

The authors name pricing as the weak point: when effect types are misdeclared, or a shared trigger correlates losses that the charges assumed independent, realised loss can still exceed what the ledger accounted for. The trusted base is wider than the ledger: the registry and its auditors, the tool wrappers, the pricing service and principal attribution (§4). They say the study does not show value-at-risk to be the right measure, does not exercise the full reserve-confirm-cancel lifecycle or capability delegation, and measures safety optimistically and liveness pessimistically (§6). Hard budgets across hosts need coordination on every violating spend (§6). "Conservative, dependency-aware pricing remains the central open problem" (abstract). A careful reader adds (inference): the guarantee is about declared units; where an effect is physical harm and not money, the charge is not defined by the paper, which mentions vector charges only as a possibility.

## Against the wiki

- [The broker](https://silentzero.ooo/wiki/design/broker.html.md): **extends** with a limit on cumulative exposure across agents, which the paper's broker, as the paper describes it, does not have.
- [Agent operating systems](https://silentzero.ooo/wiki/concepts/agent-operating-systems.html.md): **extends** ([Towards an Agent Operating System](https://silentzero.ooo/wiki/sources/2026-steinder-towards-agent-operating.html.md) likewise proposes classes of reversible, compensable and irreversible actions).

## For Silent Zero

Our reading: the paper's Section 5 binds each permitted action to recipients, data and parameters and defines revocation; it does not account for the sum of what many agents are allowed to do. For a robot the exposure is not money, and the paper's answer to harm in the physical world is the safety loop; the charge as a vector, which the authors mention, would have to cover it. The paper does not name this work. See [The broker](https://silentzero.ooo/wiki/design/broker.html.md).

## Related pages

- [The broker](https://silentzero.ooo/wiki/design/broker.html.md)
- [Agent authority designs](https://silentzero.ooo/wiki/concepts/agent-authority-designs.html.md)
- [Agent operating systems](https://silentzero.ooo/wiki/concepts/agent-operating-systems.html.md)
- [AaOS](https://silentzero.ooo/wiki/sources/2026-huang-agent-runs-ring.html.md)
- [Towards an Agent Operating System](https://silentzero.ooo/wiki/sources/2026-steinder-towards-agent-operating.html.md)
