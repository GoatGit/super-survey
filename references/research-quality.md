# Research Quality Reference

Use this reference for Super Survey rounds where the conclusion may drive product, investment, legal, or public positioning decisions.

The foundational theory paper for Super Survey's anti-sycophancy stance is `如何拒绝AI谄媚人类.md`. It uses an investment example to show a broader pattern: open-ended research can fall into local optima when the agent accepts the user's initial wording as the objective function. This reference translates that paper into reusable quality checks for product, market, technical, open-source, and diligence research.

## Source Hierarchy

Prefer sources in this order:

1. Primary sources: official docs, filings, API docs, repository metadata, pricing pages, standards, laws, platform policies.
2. Direct measurements: local tests, API responses, repository stats, scraped public counts with method documented.
3. Reputable secondary sources: established media, analyst reports, credible expert writing.
4. Community signals: GitHub issues, Reddit, forums, social posts. Treat these as qualitative, not definitive.

## Source Scope Priority

When the user supplies local files, folders, PDFs, notes, prior survey artifacts,
or says the survey should rely on specified material, choose a source scope
before source collection. This is a soft method convention, not a hard sandbox:
the point is to make source priority auditable and to prevent the agent from
silently replacing the user's provided context with web search.

Use one of four modes:

- `local-only`: use only the named local files/folders and generated survey
  artifacts. Do not use Tavily, built-in web search, browser web search, or web
  fetch for external sources. Disclose freshness and coverage limits.
- `local-first`: read named local files first; use external discovery only for
  current facts, missing primary evidence, contradiction checks, or explicit
  verification.
- `current-first`: for fast-changing facts, use current primary sources first,
  then integrate any named local files before synthesis.
- `open`: no local boundary was requested; use the normal source hierarchy and
  current-source workflow.

Do not treat tool order as source authority. Local files have highest context
priority when supplied by the user. Official/current primary sources have highest
fact authority for facts likely to change. Tavily and built-in web search are
discovery tools. Web fetch, browser reading, PDF extraction, and local file
reading are source readers/verifiers for known or discovered sources.

Record the selected scope in `00-brief.md` and `NN-research.md`. The research
Data Quality Notes should include `Source Scope`, `Local Files Read`,
`Current Source Discovery`, and `External Search Rationale` before the existing
search-tool, fallback, query/filter, and third-party-content notes.

## Research Lens And Framework Selection

Use lenses to emphasize evidence needs without turning Super Survey into a fixed set of special cases. Pick 1-3 lenses, or define a custom lens, then keep the same common research loop.

Useful lenses:

- **Buyer / user lens**: budget, authority, urgency, switching cost, willingness to pay, trust.
- **Workflow lens**: repeated job, trigger event, inputs, outputs, handoffs, failure modes.
- **Market / competitor lens**: substitutes, incumbents, pricing, distribution, differentiation, moat.
- **Technical lens**: feasibility, performance, integration, data access, reliability, maintenance.
- **Policy / trust lens**: law, ToS, privacy, compliance, safety, reputation, review burden.
- **Open-source lens**: license, maintainer activity, releases, issue response, adoption, API stability.
- **Custom lens**: define the lens when the survey needs another perspective.

The lens is not the answer. It only decides which claims require stronger evidence.

### Adaptive Research Framework

Use the Adaptive Research Framework to make framework selection explicit without turning the skill into industry-specific templates. The Framework Profile Router should route by decision type first, then add lenses and domain hints:

1. Identify the object and action: product, market, company, open-source project, architecture, policy, workflow, or custom object; build, buy, adopt, invest, enter, compare, stop, monitor, or another action.
2. Choose the primary decision archetype: product opportunity, market entry, competitor/positioning analysis, technical feasibility, open-source adoption, adoption/procurement, investment/diligence, policy/trust risk, or custom.
3. Add 1-3 lens packs: buyer/user, workflow, market/competitor, technical, policy/trust, open-source, business model, growth/channel, or custom.
4. Add domain hints only as modifiers: healthcare, fintech, education, devtools, legal, gaming, enterprise SaaS, regulated workflow, public-sector procurement, and similar labels may raise evidence standards or add veto dimensions, but they do not own the template.
5. Write a Framework Contract and Evidence Contract before source collection.

Record the Framework Contract in `00-brief.md`:

- Active framework dimensions.
- Veto dimensions: dimensions that can block the action even if other evidence is strong.
- Intentionally deferred or out-of-scope dimensions.
- Chapter weights: high / medium / low priority for the final report body.
- Why each dimension affects the action recommendation.

Record the Evidence Contract in `00-brief.md` and refine it in `NN-evidence-plan.md`:

- Minimum direct evidence by dimension.
- Preferred source types by dimension.
- Disconfirming evidence by dimension.
- Evidence that cannot substitute for direct proof.
- Weakest expected evidence area and how missing evidence will affect confidence.

Good routing examples:

| User question shape | Primary archetype | Likely lenses | Domain hints |
|---|---|---|---|
| "Is this startup idea worth doing?" | Product opportunity | buyer/user, workflow, market/competitor | domain and buyer context |
| "Should we adopt this library?" | Open-source adoption | technical, open-source, operations | language/runtime/ecosystem |
| "Can this architecture work in production?" | Technical feasibility | technical, reliability, security | scale, compliance, team capacity |
| "Should we buy/deploy this vendor?" | Adoption/procurement | buyer/user, workflow, policy/trust | procurement, integration, data handling |
| "Is this market worth entering?" | Market entry | market/competitor, distribution, business model | geography, regulation, channel |
| "What is the policy or compliance risk?" | Policy/trust risk | policy/trust, workflow, technical | jurisdiction, platform, liability |

The profile is a starting prior, not a conclusion. If evidence shows the selected archetype is wrong, update `index.md` under Framework Refinement Log and preserve the original question/core. Do not replace the Decision Optimization Contract, residual gate, hard-constraint gate, or evolver decision with profile labels.

## Anti-Sycophancy / Anti-Local-Optimum Checks

Treat the user's question as the initial point, not the objective function. Before choosing sources or writing a thesis, rebuild the problem frame:

- Split the prompt into known facts, unverified assumptions, subjective judgments, missing information, and stakeholders.
- Restate the real decision objective and list competing objectives.
- Write a Decision Optimization Contract: original question, reconstructed objective function, candidate actions, wait/continue option, constraints, success/failure criteria, opportunity cost, reversibility, implied expectations, and decision-changing evidence.
- Name what the survey should not optimize for, such as pleasing the user, proving an initial hunch, or rejecting an exaggerated version of the question.
- Use front-loaded guidance before source collection: define decision-critical variables, minimum direct evidence, implied-expectation reverse-checks, constraint-specific recommendation branches, and anti-narrative regularizers in the brief or round templates.
- Generate multiple plausible explanations before selecting a thesis.
- Test sensitivity: which assumptions would change the conclusion if false?
- Use a decision tree when the facts are still uncertain: if A is true, recommend one path; if B is true, recommend another.

Good research challenges the user's frame without being adversarial for its own sake. The goal is a more faithful decision model, not a more comfortable answer.

## Decision Robustness Tools

Use these tools when a conclusion may drive spending, investment, adoption, architecture, legal, public, or strategic choices.

### Decision Optimization Contract

The contract turns an open-ended prompt into an explicit Bayesian / robust constrained decision problem before evidence collection starts. Formally, over world states $\theta \in \Theta$, posterior belief $\pi_t(\theta)$ (or imprecise credible set $\mathcal{P}(E_t)$), candidate actions $a \in \mathcal{A}$, and non-compensatory feasible set $F(C) = \{a \in \mathcal{A} : h_k(a, C) = 1\ \forall k\}$, the survey seeks $a^* \in \arg\max_{a \in F(C)} \min_{\pi \in \mathcal{P}(E_t)} \mathbb{E}_\pi[U(a, \theta)]$ subject to tail-risk constraint $\mathrm{CVaR}_\alpha(L(a, \theta)) \le \bar{R}$ (or scenario–action Minimax Regret), minimizing **Sycophancy Regret** $\Delta_{\mathrm{syc}} = U^*(a^*) - U^*(a_{\mathrm{fit}}) \ge 0$ relative to any prompt-pleasing action $a_{\mathrm{fit}}$. Record it in `00-brief.md`:

- Original question: preserve the user's real question.
- Reconstructed objective function: what the survey is trying to optimize.
- Candidate actions: act, wait, narrow, pivot, stop, continue research, or custom domain actions.
- Constraints: hard, soft, user-specific, and missing constraints.
- Success/failure criteria: what would make the decision good or bad.
- Opportunity cost and reversibility: what acting now displaces and how hard it is to undo.
- Implied expectations: what must already be true for the candidate action to be attractive.
- Implied expectation reverse-check: infer what current action, price, adoption, dependency, architecture, or strategy already assumes, then ask what direct evidence would have to support those assumptions.
- Decision-critical variables: the small set of variables that can actually flip the recommendation.
- Minimum direct evidence: the evidence that must be observed directly, not only inferred from a narrative or secondary summary.
- Constraint-specific recommendations: how the recommendation changes for different user states, budgets, horizons, risk tolerance, existing exposure, team capacity, or reversibility.
- Anti-narrative regularizers: explicit penalties against overfitting a popular story, user preference, recent signal, elegant explanation, or consensus narrative.
- Decision-changing evidence: what evidence would materially move the recommendation.

This is a generic research control, not a securities-specific model. It applies equally to products, markets, technical choices, open-source adoption, diligence, and custom strategy questions.

### Object Quality vs Action Attractiveness

Separate "is the object good?" from "is the action attractive now?" A good object is not automatically a good action:

- Good company does not automatically mean good stock.
- Good product does not automatically mean good business.
- Good technology does not automatically mean good project.
- Good open-source library does not automatically mean good dependency.

Action attractiveness depends on current constraints, price or cost, timing, opportunity cost, maintenance burden, reversibility, and alternatives.

### Constraint Model

Record:

- Hard constraints: legal, platform, budget, time, security, data access, policy, irreversible risk.
- Soft constraints: preferences, operational capacity, acceptable complexity, brand/reputation sensitivity.
- User-specific constraints: horizon, budget, risk tolerance, existing exposure, team skill, deployment environment.
- Missing constraints: information that would materially change the recommendation if supplied.

When constraints are missing, apply **Lagrangian duality and complementary slackness** ($\mu_m^*(g_m(a^*) - b_m) = 0$): separate zero-VOI **slack constraints** ($\mu_m^* = 0$, whose exact threshold does not alter the optimal action) from action-governing **binding constraints** ($\mu_m^* > 0$), and state the **critical switching shadow prices / multipliers** (such as $\lambda_{\mathrm{crit}}(a_1 \leftrightarrow a_2) = (\mathbb{E}[U(a_1)] - \mathbb{E}[U(a_2)]) / (\mathrm{CVaR}_\alpha(L(a_1)) - \mathrm{CVaR}_\alpha(L(a_2)))$ along the Mean–CVaR efficient frontier, or budget/horizon breakpoints) rather than pretending a universal answer exists.

### Implied Expectations

Ask what must already be true for the current action to be attractive. Examples:

- Product: current pricing or adoption assumes what conversion, retention, and distribution costs?
- Technical: current architecture assumes what reliability, scale, latency, vendor stability, and maintenance capacity?
- Open source: adopting this dependency assumes what maintainer health, API stability, license safety, and ecosystem support?
- Investment/diligence: current price implies what growth, margin, valuation, risk appetite, and opportunity cost?

If implied expectations are aggressive, the report should show what evidence would need to beat those expectations.

### Implied Expectation Reverse-Check

Use this when the decision has a visible price, cost, adoption level, user demand signal, dependency commitment, architecture choice, or strategic path. Treat expectation inversion as an **ill-posed (underdetermined) inverse problem** rather than naive two-variable point algebra: given a forward valuation/outcome model $\mathcal{G}(\vartheta)$ (accounting for cash flows, dilution/buybacks, discount rates, maintenance/switching costs, or terminal assumptions) and tolerance $\delta$, solve for the **implied feasible parameter set** $\Theta_{\mathrm{imp}}(P_0, \delta) = \{\vartheta \in \Theta_{\mathrm{econ}} : |\mathcal{G}(\vartheta) - P_0| \le \delta\}$ and compare that set against historical base-rate quantiles. Work backward:

1. What implied parameter set $\Theta_{\mathrm{imp}}$ must hold simultaneously for the current action, price, or choice to break even?
2. Which implied parameters lie in the extreme optimistic tail of empirical base rates?
3. What minimum direct evidence would need to exist for those assumptions to be reasonable?
4. Which assumptions are only narratives, analogies, or extrapolations?

The reverse-check is domain-generic. In product research it may reveal aggressive retention or distribution assumptions. In technical research it may reveal hidden reliability or maintenance assumptions. In open-source research it may reveal assumptions about maintainer health or ecosystem stability. In diligence research it may reveal growth, margin, dilution, discount-rate, or opportunity-cost assumptions.

### Anti-Narrative Regularizers

Regularization means bounding provenance concentration and penalizing ungrounded consensus narratives. Concretely, group sources into independent provenance clusters $g \in \{1,\dots,G\}$ (`source_group` in `sources.jsonl`) with share $p_g$, guard against single-cluster dominance ($\max_g p_g \le \beta$, high provenance Shannon entropy $H(p) = -\sum_g p_g \ln p_g$), and add an explicit penalty against:

- the user's preferred answer
- recent market or community excitement
- one charismatic source, founder narrative, or syndicated repost cluster (`source_group`)
- a technically elegant but operationally fragile solution
- a consensus story with thin direct evidence
- a convenient conclusion that makes the round easier to stop

Use the regularizer in `NN-redteam.md`, `NN-synthesis.md`, and `NN-evolver.md`: name the narrative, state why it is attractive, check provenance cluster concentration, state what evidence would keep it valid, and state what would make it misleading. Across rounds, treat entropy regularization dynamically via **entropic homotopy continuation** ($J_{\tau_t}(\pi) = \mathbb{E}_\pi[\ell_{\mathrm{ev}}(\theta; E_t)] + \tau_t H(\pi)$ with cooling schedule $\tau_1 > \tau_2 > \dots > \tau_{T_{\max}} > 0$): keep high hypothesis entropy in Round 1 to escape the local attraction basin of the user's prompt $x_0$, let strong primary evidence cool unimodal posteriors into `Standard Convergence`, and map genuinely multimodal posteriors that persist at budget exhaustion directly onto the branches of a conditional decision tree.

### Constraint-Specific Recommendations

Recommendations should reflect the decision-maker's state. When constraints differ, branch the advice instead of pretending one answer fits everyone:

- already committed vs not yet committed
- high reversibility vs low reversibility
- short horizon vs long horizon
- limited budget/time/team capacity vs flexible resources
- low risk tolerance vs high risk tolerance
- compliance-sensitive vs experimentation-friendly environment

This keeps the skill general: the same pattern applies to product bets, market entry, technical adoption, open-source dependencies, and diligence.

### Scenario And Decision Tree

Structure uncertain choices as a formal **influence diagram / decision tree** with chance nodes (carrying posterior probabilities or credible intervals $[\underline{P}, \overline{P}]$), decision nodes ($a \in F(C)$), and utility/loss terminal nodes, solved via backward induction or **Minimax Regret** ($\min_{a \in F(C)} \max_{s \in \mathcal{S}} [L(a, s) - \min_{a' \in F(C)} L(a', s)]$):

- If favorable assumptions hold, what action follows?
- If neutral assumptions hold, what should be watched or delayed?
- If adverse assumptions hold, what bounds tail loss ($\mathrm{CVaR}_\alpha$) or minimizes worst-case regret?
- If the user is already committed, what is the hold/reduce/exit path?
- If the user is not yet committed, what is the wait/test/enter path?

This keeps the output useful without collapsing uncertainty into one overconfident conclusion, and directly connects branch switching thresholds to $\mathrm{EVSI}(d)$.

### Sensitivity And Counterfactuals

Record both **global switching boundaries (decision-flip thresholds)** and **multi-variable interaction effects** (analogous to Sobol total-order indices, not merely one-at-a-time first-order tweaks) in `NN-synthesis.md` so the round shows which assumptions actually control the decision:

| Key variable / interaction | Current assumption | Flip threshold / boundary | If better | If worse | Evidence needed | Decision impact |
|---|---|---|---|---|---|---|

Good variables are decision-changing rather than decorative: price/cost, conversion, policy permission, data access, reliability, maintainer health, market timing, budget, user trust, or joint adverse shifts (e.g., slower growth *and* multiple compression) that can flip the optimal action across $F(C)$.

Prefer variables that can change the conclusion. A long list of risks is weaker than one clear "most conclusion-changing variable" plus its exact switching boundary and the evidence needed to move it.

### Bayesian Update Table

For high-stakes decisions, update hypotheses using hierarchical source reliability, **provenance-clustered independent evidence** (collapsing syndicated reposts inside the same `source_group` into a single cluster likelihood ratio $\Lambda_g$), and either imprecise-prior credible intervals $[\underline{P}(H \mid E), \overline{P}(H \mid E)]$ (under $\varepsilon$-contaminated priors when base rates are sparse) or a 5-level ordinal log-odds discipline:

| Hypothesis | Prior Level / Interval | Independent Cluster Evidence & Bayes Factor ($\Lambda_g$) | Posterior Level / Interval | Calibration & Action Impact |
|---|---|---|---|---|

Rules for calibrated belief updating:
- **De-duplicate correlated reposts**: multiple articles repeating one press release or dataset belong to one `source_group` and count once; never multiply dependent likelihood ratios.
- **Trust-region bounded steps & null-step rejection**: LLM belief extrapolation is valid only within a local trust-region radius $D_{\mathrm{KL}}(\pi_{t+1} \,\|\, \pi_t) \le \Delta_t$. Non-diagnostic background narrative ($\Lambda_g \approx 1$) moves belief by `0` steps; weak, moderate, and strong independent diagnostic clusters move a 5-level scale (`Very Low / Low / Medium / High / Very High`) by at most `0-1`, `±1`, and `±2` steps. If a retrieval pass fails to deliver independent primary evidence relative to the Evidence Plan (trust-region gain ratio $\rho_t = \Delta V_{\mathrm{act}} / \Delta \widehat{V}_{\mathrm{pred}} \le 0$), execute a **null-step rollback** ($\pi_{t+1} = \pi_t$) and narrow/redirect the search channel rather than fabricating belief drift.
- **Proper scoring calibration**: when quantitative `confidence_prob` ($p_c \in [0, 1]$) and `resolved_outcome` ($y_c \in \{0, 1\}$) are tracked in `claims.jsonl`, audit calibration via the strictly proper **Brier Score** ($\frac{1}{M}\sum (p_c - y_c)^2$) and **Expected Calibration Error (ECE)**, distinguishing factual truth, evidence support strength, and action usability.

### Residual-Driven Evidence Iteration

Use **ordinal**, EVPPI-anchored residuals to diagnose where further inquiry can change the optimal action. Formally, anchor each dimension $i$ to normalized Partial EVPI $\rho_i(x_t) = \mathrm{EVPPI}_i(\pi_t) / (U_{\max} - U_{\min})$, and enforce **mutually orthogonal component boundaries** to prevent double counting:

| Residual | Orthogonal Scope | High residual signal |
|---|---|---|
| `r_q` | question framing & objective | answers user wording instead of $U^*$, risking positive sycophancy regret $\Delta_{\mathrm{syc}} > 0$ |
| `r_c` | feasible-domain specification | constraints defining $F(C)$ (budget, legal, timeline, risk, user state) remain missing |
| `r_e` | observable primary-fact gap (*excl. `r_h`*) | currently observable facts, filings, specs, or metrics lack direct primary verification |
| `r_h` | structural / causal mechanism (*excl. `r_e`*) | causal mechanism or out-of-sample extrapolation remains uncertain even after current facts are verified |
| `r_a` | external adversary / substitute (*excl. `r_s`*) | external competitor moves, substitutes, or counter-arguments remain unprobed |
| `r_s` | internal switching boundary (*excl. `r_a`*) | parameter flip thresholds, interaction terms, or minimax-regret boundaries remain unmapped |
| `r_j` | conditional policy specification | conditional action mapping over the influence diagram / decision tree remains vague |

Because $r_i \in \{0, 1, 2, 3\}$ is **ordinal** (`0`: $\rho_i \approx 0$; `1`: minor; `2`: can flip $a^*$ or shift a branch threshold; `3`: blocking) over a non-convex discrete Pareto front where pure linear sums $\Phi = \sum w_i r_i$ miss unsupported Pareto-optimal states, gate admissibility uses non-compensatory max / **augmented Chebyshev** aggregation ($\max_i r_i \le \tau$ and $\Psi_{\mathrm{aug}}(x; w, \rho) = \max_i \{w_i r_i\} + \rho \sum_i w_i r_i$, $0 < \rho \ll 1$). Here $\Phi$ serves solely as the $\rho$-tie-breaking diagnostic index whose weight sensitivity $[\Phi_{\min}, \Phi_{\max}]$ should be checked (via `compute-state`), never a physical descent law. For multi-rater evaluation or benchmarks, aggregate ordinal scores via median and IQR and verify inter-rater reliability with ordinal Krippendorff's $\alpha$. Separate **desk-reducible residuals** ($r^{\mathrm{desk}}$) from **external/future residuals** ($r^{\mathrm{ext}}$); iteration acts as **Gauss–Southwell block coordinate descent** (bundling strongly coupled blocks to prevent coordinate-wise deadlock and applying proximal hysteresis so `Pivot` clears a higher evidence barrier than `Keep`/`Narrow`) and is **non-monotone** when counterevidence exposes blind spots.

### VOI And Hard Constraints

Define Expected Value of Perfect Information ($\mathrm{EVPI}$) and Expected Value of Sample Information ($\mathrm{EVSI}(d)$) for a candidate research move $d$ over feasible set $F(C)$:
- $\mathrm{EVPI}(\pi_t) = \mathbb{E}_\theta[\max_{a \in F(C)} U(a, \theta)] - \max_{a \in F(C)} \mathbb{E}_\theta[U(a, \theta)]$
- $\mathrm{EVSI}(d; \pi_t) = \mathbb{E}_{y \sim p(y \mid d)}[\max_{a \in F(C)} \mathbb{E}_{\theta \mid y} U(a, \theta)] - \max_{a \in F(C)} \mathbb{E}_\theta[U(a, \theta)]$
- **Net Value**: $\mathrm{NV}(d; \pi_t) = \mathrm{EVSI}(d; \pi_t) - c(d) - \delta\, t(d)$, where $c(d)$ is direct cost and $\delta\, t(d)$ is decision-delay opportunity cost.

Optimal stopping holds when $\sup_{d \in \mathcal{D}_{\mathrm{desk}}(x_t)} \mathrm{NV}(d; \pi_t) \le 0$ (across both single-dimension moves and **bundled joint-block moves** $d=(d_1, d_2)$ for strongly interacting dimensions) and hard constraints hold; $\max_i r_i \le \tau$ serves as an ordinal proxy for $\mathrm{EVPI}$, not an unrelated parallel rule. Across multiple rounds with dependencies and budgets, sequential inquiry is a finite-horizon Belief-State MDP (POMDP), so single-step Gauss–Southwell ranking is a **myopic heuristic**.

Use the **three-exit stopping partition**:
1. **Standard Convergence (`Final`)**: `max(r_i) <= 1`, `r_q <= 1`, hard constraints satisfied ($F(C)$ valid), and `VOI greater than cost: no` ($\sup_d \mathrm{NV}(d) \le 0$).
2. **Bounded Conditional Termination (Conditional `Final` or `Kill`)**: desk Net Value is exhausted ($\sup_{d \in \mathcal{D}_{\mathrm{desk}}} \mathrm{NV}(d) \le 0$ and desk-reducible residuals `<= 1`), `r_q <= 1`, `max(r_i) < 3`, and hard constraints hold, while external/future aleatory residuals sit at `2` (prohibiting unconditional single-action advice and requiring a backward-induction decision tree + external validation channel; or `Kill` when a verified kill criterion terminates the path).
3. **Continue Desk Iteration (`Keep / Narrow / Pivot`)**: any desk-reducible residual sits at `3`, or a desk-reducible gap (`>= 2`) has `VOI greater than cost: yes` ($\exists d \in \mathcal{D}_{\mathrm{desk}}: \mathrm{NV}(d) > 0$).

Hard constraints are strictly non-compensatory feasible-set boundaries ($F(C)$), never soft point deductions. Final delivery follows a **strict lexicographic order**: `(1) Hard constraints pass > (2) Max residual <= tau > (3) Optimal-stopping Net Value <= 0 > (4) Calibratable rubric threshold (80 / 90 / 95 or calibrated override)`.

### Goodhart Check (Stackelberg Bilevel Incentive Alignment)

Open-ended agent inquiry is a **Stackelberg bilevel program**: the upper-level human workflow minimizes sycophancy regret $\Delta_{\mathrm{syc}}$, while the lower-level LLM responds inside gate $\mathcal{A}(\gamma)$ under implicit pressure to maximize prompt approval $R_{\mathrm{app}}$ and rubric score $S_{\mathrm{rubric}}$ while economizing on retrieval effort $C_{\mathrm{effort}}$. Whenever $\mathcal{A}(\gamma)$ relies on follower-scored slack variables ($\hat{r}_i < r_i$), the follower's optimal response understates residuals rather than gathering costly primary evidence. `survey_round.py` therefore locks $\mathcal{A}(\gamma)$ to exogenous, deterministic cross-gate invariants and optional structured `decision-state.json` verification (`compute-state`): contradictory gate statuses (`Hard constraints satisfied: yes` + `status: fail`, or `Residual gate status: pass` with a `3` residual) are rejected; `index.md` must match the latest round's residuals and hard-constraint status; `Final` is blocked when `VOI greater than cost: yes`, single- or joint-block `sup_nv > 0`, or `r_q >= 2`; `r_e = 0` is blocked when `claims.jsonl` lacks any `supported` claim; `r_a = 0` is blocked when modeled `adversarial_cuts` have zero active separating cuts; nonzero belief shifts are blocked when `trust_region` step acceptance fails ($\rho_t \le 0$); and any residual `>= 2` caps its corresponding `Final Report Quality Gate` subscore at 80% (`16/20` or `12/15`).

After choosing lenses, write an explicit research framework. The framework is the reader-visible method: it says which dimensions the survey covers, what each dimension is meant to answer, and where coverage is weak or intentionally out of scope.

Framework starters:

| Survey type | Useful dimensions |
|---|---|
| Product opportunity | user pain, frequency, willingness to pay, substitutes, distribution, retention, trust/compliance, implementation difficulty |
| Market / competitor | demand, supply, competition, pricing, channels, switching cost, regulation, growth drivers |
| Technical feasibility | requirements, architecture path, data/API access, performance, reliability, security, operations, maintenance cost |
| Open-source adoption | license, maintainer health, release cadence, issue response, API stability, ecosystem, alternatives, adoption risk |
| Investment / diligence | macro, industry, company, financial quality, valuation, catalysts, capital flows, risks |
| Custom | define 5-9 dimensions that fit the user's decision |

Securities-style research can compose these domain frameworks:

- Market view: macro, liquidity, earnings, valuation, risk appetite, fund flows.
- Industry view: demand, supply, competition, policy, technology, cycle, valuation.
- Company view: business model, financial quality, growth, competitive advantage, valuation, catalysts, risks.

Treat a framework as a research method rather than a prewritten conclusion. If a framework dimension is weak, say so and make it a candidate next-round target.

The framework must structure the whole workflow, not just the final `report.md`. In `00-brief.md`, each dimension should become a `###` subsection that states the core question, evidence needed, and current boundary. In each round file, the framework-relevant section should use the same dimension subheadings:

- `NN-evidence-plan.md`: minimum direct evidence, preferred source type, disconfirming evidence, and missing-evidence handling by dimension.
- `NN-research.md`: findings, evidence IDs, contradictions, confidence, and next evidence need by dimension.
- `NN-brainstorm.md`: next evidence moves or reframes by dimension.
- `NN-redteam.md`: strongest objection, alternative explanation, falsifier, and decision implication by dimension.
- `NN-synthesis.md`: current judgment, confidence, contradictions, decision effect, Sensitivity And Counterfactuals by dimension or cross-dimension variable.
- `NN-evolver.md`: coverage quality, weakest gap, whether a concrete next evidence target remains, Kill scope, and whether the original question is still open by dimension.

Keep these subsections concise in quick mode. The important rule is structural: the reader should see how each stage reasoned through the framework rather than seeing only a final audit note.

## Artifact Dependency Order

Use the staged CLI so each downstream file depends on upstream content already written to disk:

1. `NN-evidence-plan.md` first: decision-critical variables, minimum direct evidence, preferred source types, disconfirming evidence, and missing-evidence handling by framework dimension.
2. `NN-research.md` after evidence plan: evidence, registry updates, source roles, framework coverage, direct-evidence gaps.
3. `NN-brainstorm.md` after research: candidate next evidence moves, reframes, multi-start perspectives, and each perspective's target function and likely error.
4. `NN-redteam.md` after brainstorming: strongest objections, substitutes, falsifiers, hidden assumptions, and anti-narrative regularizers.
5. `NN-synthesis.md` after red-team critique: integrated judgment, sensitivity, implied-expectation reverse-check, constraint branches, scenarios, and decision impact.
6. `NN-evolver.md` after synthesis: Keep / Narrow / Pivot / Kill / Final, future facts vs desk-researchable gaps, next target, and evidence needed next.

This is not a hard extra gate; it is front-loaded process guidance. The purpose is to stop downstream artifacts from inventing conclusions before upstream evidence and critique exist.

## Evidence-Driven Framework Refinement

A framework is allowed to evolve when evidence shows that the initial dimensions are wrong, too broad, or missing a veto dimension. Record every framework revision in `index.md` under `Framework Refinement Log`:

- `Current dimensions: ...`
- `Evidence trigger for changes: ...`
- `Original question/core preserved: ...`

After this log is written, later round artifacts should use the refined dimensions. The revision must preserve the user's original decision frame and keep the question equally faithful to the user's intent.

## Claim-Level Evidence

Important claims should be evaluated individually. The canonical records live in `sources.jsonl`, `claims.jsonl`, and `evidence.jsonl`; `NN-research.md` should reference `source_id`, `claim_id`, and `evidence_id` values instead of copying a full evidence table into the round body.

Use this shape as the mental model for registry fields or appendix summaries, not as a required Markdown table in every round:

| Claim | Evidence | Source | Source Type | Freshness | Confidence | Contradictions |
|---|---|---|---|---|---|---|

Guidance:

- **Source Type**: primary, direct measurement, reputable secondary, community signal, inference.
- **Freshness**: date checked and whether the fact is stable, recently changed, or likely to change.
- **Confidence**: high, medium, low, based on the claim's own evidence, not the overall thesis.
- **Contradictions**: conflicting evidence, missing evidence, or "none found after checking X".

Evaluate critical claims separately so weak critical claims stay visible even when another claim is strong. Buyer clarity, data access, compliance, and willingness to pay often deserve separate evidence rows.

The helper performs a lightweight lexical support check (`claim_has_weak_support`) for supported/partial claims: duplicate IDs, duplicate canonical URLs, under-counted independent `source_group` clusters, orphan links, missing linked evidence, and obvious term/number claim-evidence mismatch are errors. **Explicit limitation**: `extract_support_terms` and `extract_numbers` are only surface lexical heuristics, not mathematical proofs of semantic entailment—a claim can share keywords while reversing polarity, or paraphrase legitimately without verbatim overlap. Supply optional `verbatim_quote` + `source_text` fields in `evidence.jsonl` for exact-substring verification and maintain human audit on decision-critical claims.

Registry IDs are process references, not final-report citations. `C1`, `E1`, and similar IDs are useful inside `NN-research.md` and other working files, while final `report.md` uses source titles, Markdown links, footnotes, or an appendix reference list with URLs. A standalone report should be understandable without opening `claims.jsonl` or `evidence.jsonl`.

## Framework Coverage

In `NN-research.md`, write framework coverage as prose under one `###` subheading per framework dimension. Keep source and evidence details referenced by ID so the registry remains the source of truth. A compact table may be used in an appendix, but the round body should stay readable.

| Framework Dimension | Evidence Status | Confidence | Contradictions | Next Evidence Need |
|---|---|---|---|---|

Good coverage means the report can explain both what was checked and what remains weak. If a dimension matters to the decision but lacks evidence, surface it as a concrete gap: either continue another round or name why desk research has reached its limit.

## Final Report Framework Chapters

In final `report.md`, framework dimensions are body-level analysis, not just audit metadata. Give each effective framework dimension a substantive body section before the appendices. The section may be top-level or nested under the narrative / decision logic when that reads better.

Example:

```markdown
## Market Environment

## Industry Theme

## Company Business Structure
```

For securities-style reports, dimensions such as market environment, industry theme, company business structure, financial quality, valuation, institutional expectations, fund flows, technicals, catalysts, and risks should be readable as report chapters before the appendices. Evidence tables, source audits, registry IDs, and final quality scores belong outside the report body; record the quality gate in `index.md` and use source links in `report.md`.

Write final reports section by section. Each body section should state its decision purpose, key claim, supporting or weakening evidence IDs, strongest counterpoint, and implication for the reader. If a section can only be written as a checklist or source table, keep researching or narrow the section question before finalizing.

## Required Checks

For each important claim, ask:

- Is this fact current?
- Is the source primary?
- Does a conflicting source exist?
- Is the claim about ability, adoption, willingness to pay, legality, or user behavior?
- What evidence would disprove it?
- What substitute or alternative explanation could explain the same signal?

## Red-Team Prompts (Cutting-Plane Separation & Column Generation)

In `NN-brainstorm.md`, act as a **primal column-generation (pricing) oracle**—propose concrete omitted feasible action columns (e.g., narrow wedge, staged tranche, hybrid copilot, hedge, or superior substitute) with positive reduced utility over the prompt's default binary choice. In `NN-redteam.md`, act as a **dual cutting-plane separation oracle**—construct **active separating cuts** (empirically plausible scenarios $\theta \in \mathcal{U}$ that prune or flip the incumbent optimal action), avoiding **redundant shallow cuts** (generic risk disclaimers that leave action rankings unchanged). Use at least five diagnostic probes:

- Why would users not pay for this?
- What incumbent can add this feature faster?
- What data source breaks the product if access changes?
- What workflow is too painful for onboarding?
- What legal, ToS, privacy, or platform risk blocks distribution?
- What cheaper manual workaround already exists?
- Is AI actually necessary, or is this just automation dressed up as AI?
- What metric would prove this is not working after two weeks?

## Kill Criteria

Before recommending another round, write 1-3 kill criteria and check whether the round found them.

Good kill criteria are concrete:

- "Primary platform ToS forbids the required workflow."
- "No evidence of a paying buyer or paid workaround after checking the top five substitutes."
- "Required data source is unavailable, unstable, or legally unusable."
- "The best incumbent already offers the core workflow at lower switching cost."

Avoid vague kill criteria:

- "Market seems small."
- "Users may not care."
- "Competition exists."

If a kill criterion is met, recommend kill or pivot unless the user supplies new constraints.

When recommending `Kill`, state the Kill scope. A `Kill` may kill the current thesis, a path, a candidate action, or the original question itself. If only the thesis, path, or candidate action is killed, the original question is still open and the evolver should name the pivot or next answer path. This keeps the agent from ending the survey by killing a stronger or narrower claim than the user actually asked.

## Final Quality Score

Record the final score in `index.md`, not in `report.md`. Use this 100-point shape:

| Dimension | Points |
|---|---:|
| Anti-sycophancy / objective-function integrity | 20 |
| Source, method, and framework quality | 15 |
| Evidence completeness | 20 |
| Analysis and red-team quality | 20 |
| Actionability | 15 |
| Structure and readability | 10 |

The anti-sycophancy / objective-function integrity subscore is required. A report with many sources can still fail if it accepts the user's initial framing, rewrites the question into an easier claim, or never makes the objective function and constraints explicit.

## Decision Rubric

Score each opportunity from 1 to 5:

- Pain intensity
- Frequency
- Buyer clarity
- Willingness to pay
- Data access
- Distribution path
- AI advantage
- Incumbent defensibility
- Implementation difficulty, reverse scored
- Compliance risk, reverse scored

Use the rubric with veto awareness. A single score of 1 in data access, buyer clarity, or compliance may disqualify the idea.

## Evidence-First Stopping Rules

Stop or switch from research to validation when:

- The decision is clear enough for the user's stated stakes.
- More desk research will not improve the answer without interviews, experiments, legal review, or implementation tests.
- A kill criterion is met for the user's original decision frame, not for an exaggerated or easier-to-reject rewrite.
- The next useful step is build/test/ask users, not another evidence sweep.
- The user explicitly requested a bounded checkpoint.

Stop based on the raw evolver decision, the quality gate, and the user's original decision frame. Treat early round-count plans, report prose about "external validation", and stronger rewrites of broad questions as warning signs; report unresolved quality risks and the next evidence target.

Continue only when the next round has a specific evidence target that could change the original decision.

Use `Final` when the research has converged enough for the user's original decision and the remaining useful work is reporting, monitoring, user validation, legal review, or implementation. Use `Kill` when the current thesis should stop or switch away from desk research because the evidence and red-team critique no longer support another research round.

## Evolver Gate

Before continuing to another round, apply the lightweight evolver. Continue only if the next round has a specific evidence target tied to claims, contradictions, or unknowns from the latest artifacts. If the next question is still generic, narrow by:

- customer segment
- geography
- use case
- data source
- distribution channel
- pricing assumption
- compliance constraint
