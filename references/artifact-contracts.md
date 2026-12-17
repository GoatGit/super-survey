# Artifact Contracts

Use this reference when authoring, reviewing, or debugging Super Survey round
artifacts. `SKILL.md` keeps the execution protocol concise; this file preserves
the detailed content contract for each staged artifact.

## Contents

- Evidence Plan
- Research
- Post-Research Brainstorming
- Redteam
- Synthesis
- Evolver
- Index
- Final Report
- Quick Mode

## Evidence Plan

`NN-evidence-plan.md` should contain:

- Round decision target for this round, tied to the original question and the latest `index.md` state.
- Target residual to reduce: identify the primary residual block (`r_q`, `r_c`, `r_e`, `r_h`, `r_a`, `r_s`, or `r_j` via Gauss–Southwell greedy selection—or a bundled joint block `(r_i, r_k)` when two complementary dimensions exhibit strong interaction and only flip the decision together), why this is the steepest useful direction, planned evidence gain baseline (for trust-region step validation), expected information value, research cost, and the result that would make another desk-research round unnecessary.
- Decision-critical variables that could change the recommendation.
- Minimum direct evidence: what must be observed directly, what is only background, what cannot substitute for direct proof, and how the Framework Profile Router / Evidence Contract changes those requirements.
- Source plan: primary or official sources, source scope (`local-only`, `local-first`, `current-first`, or `open`), local files to read first, direct measurements, registry updates, current-source search path, external-search rationale, and companion routing if needed.
- Disconfirming evidence and substitutes that would weaken or falsify the current path.
- Missing evidence handling: whether the gap needs another desk-research pass, non-desk validation, future facts, interviews, experiments, legal review, or explicit uncertainty.
- Framework evidence map: one `### <framework dimension>` subsection per brief-defined or evidence-refined dimension, naming the dimension weight, veto status, minimum direct evidence, preferred source type, disconfirming evidence, and what to do if the evidence is missing.

## Research

`NN-research.md` should contain:

- Research question for this round.
- Source registry updates by `source_id`; `sources.jsonl` remains the canonical source list (including optional `source_group` to collapse syndicated reposts or derivative citations into independent provenance clusters).
- Claim and evidence notes by `claim_id` / `evidence_id`; `claims.jsonl` (supporting optional `confidence_prob` in `[0, 1]` and post-hoc `resolved_outcome` in `{0, 1}` for Brier/ECE calibration) and `evidence.jsonl` (supporting optional `verbatim_quote` + `source_text` substring verification alongside the lexical heuristic `claim_has_weak_support`) remain the canonical evidence registry.
- Framework coverage: one `### <framework dimension>` subsection per brief-defined or evidence-refined dimension.
- For each framework dimension: findings, source role, minimum direct evidence, evidence IDs, contradictions, confidence, decision-critical variables tested, and next evidence target.
- Notes on data quality, freshness, dynamic source reproducibility, trust-region retrieval gain assessment ($\rho_t$: whether post-deduplication independent primary evidence met the planned direct-evidence gain, or yielded $\rho_t \le 0$ requiring a null-step belief hold and channel shift), source scope, local files read, external-search rationale, and whether Tavily or a fallback search path was used.

## Post-Research Brainstorming

`NN-brainstorm.md` should contain:

- Brainstorming status.
- Current framing after the research pass.
- Clarifying questions or explicit assumptions.
- Candidate next moves organized under one `### <framework dimension>` subsection per brief-defined or evidence-refined dimension.
- Multi-start perspective notes and **primal column generation (pricing oracle)**: each useful role should state its target function, needed evidence, and most likely error, and collectively surface at least one omitted feasible action column or structural hypothesis with positive reduced utility ($\Delta_{\mathrm{col}} > 0$, e.g., staged entry, hedging, narrow wedge, or superior substitute) beyond binary prompt options.
- The decision-critical uncertainty that the next evidence move would reduce.
- Preferred exploration path, not a final continue/stop decision.
- Design notes for the next round.

## Redteam

`NN-redteam.md` should contain:

- Strongest objections organized under one `### <framework dimension>` subsection per brief-defined or evidence-refined dimension, acting as a **robust cutting-plane separation oracle** that distinguishes **active separating cuts** (empirically plausible scenarios $\theta \in \mathcal{U}$ that flip or veto the incumbent recommendation) from **redundant shallow cuts** (generic risk disclaimers that leave action rankings untouched).
- Better-funded incumbent, stronger alternative, or substitute response when relevant.
- Alternative explanations or substitutes.
- Data, legal, distribution, trust, monetization, maintenance, adoption, or policy risks as relevant to the research lens.
- Anti-narrative regularizers: what popular narrative, user preference, recent signal, consensus story, or elegant explanation could be overfitting the answer.
- Kill criteria checked.
- Reasons the target audience, buyer, user, maintainer, market, or decision-maker may not care.
- What would make the thesis false.

## Synthesis

`NN-synthesis.md` should contain:

- Updated conclusion.
- Confidence: low / medium / high.
- Decision rationale: why the recommendation follows from the evidence.
- Framework-based synthesis: one `### <framework dimension>` subsection per brief-defined or evidence-refined dimension.
- Strongest dimensions, weakest dimensions, cross-dimension judgment, and framework gaps affecting confidence.
- Action attractiveness vs object quality.
- Bayesian update (trust-region 5-level ordinal belief `Very Low / Low / Medium / High / Very High` per core hypothesis with bounded step sizes `prior -> diagnostic strength -> posterior`, executing a **null-step rollback** $\pi_{t+1} = \pi_t$ when retrieval gain ratio $\rho_t \le 0$, under entropic homotopy cooling from Round-1 multi-hypothesis diversity toward convergence or multimodal branching) and decision tree.
- Sensitivity And Counterfactuals: key variables, the most conclusion-changing variable, cross-variable interaction terms, current assumptions, exact flip thresholds, favorable/adverse counterfactuals, evidence needed, desk-researchable gaps, and decision impact.
- Implied-expectation reverse-check: what current action, price, choice, adoption, dependency, architecture, or commitment already assumes, and what direct evidence would have to support those expectations.
- Constraint-specific recommendation branches (Lagrangian duality): separate zero-VOI slack constraints ($\mu_m^* = 0$) from action-governing binding constraints ($\mu_m^* > 0$), state critical switching shadow prices / thresholds ($\lambda_{\mathrm{crit}}$ on the Mean–CVaR frontier, budget/horizon breakpoints), and map what changes across user/context states.
- What changed from the prior round.
- Best next question.
- Recommended next action.

## Evolver

`NN-evolver.md` should contain:

- Probe questions and answers.
- Persona judgments.
- Raw decision: exactly one of `Keep`, `Narrow`, `Pivot`, `Kill`, or `Final`.
- Round evidence quality gate with one `### <framework dimension>` subsection per brief-defined or evidence-refined dimension.
- Residual vector `r_q/r_c/r_e/r_h/r_a/r_s/r_j`, each scored 0-3 (`0` resolved, `1` minor gap, `2` decision-level gap, `3` severe blocking gap), distinguishing desk-reducible gaps from external/future gaps, with `Any residual at 3: yes/no` matching the vector.
- Target residual for the next round (including bundled joint-block moves when complementary dimensions deadlock individually, and proximal anti-chattering justification whenever proposing a frame-level `Pivot`), action-flipping expected information value of next research, research cost, and `VOI greater than cost: yes/no` (`Final` is invalid when `VOI greater than cost: yes` or `r_q >= 2`).
- Hard constraints satisfied, blocking hard constraints, and soft residuals that can be weighted.
- Evidence coverage, weakest dimensions, implied expectation check and reverse-check, future facts vs desk-researchable gaps, anti-narrative regularizers, decision tree triggers, Bayesian update needed, Kill scope, original question still open, continue/stop implication, and next-round focus.
- Next-round target.
- Evidence needed next.

## Index

`index.md` should contain:

- Current thesis and current evidence-bound conclusion.
- Round ledger and decision log.
- Continuation status with machine-readable workflow state, pending approval, resume action, last completed stage, next research target, and why the survey is not final yet.
- Open questions and source inventory.
- Framework refinement log.
- Residual Gate: orthogonal EVPPI-anchored ordinal residual vector `r_q/r_c/r_e/r_h/r_a/r_s/r_j`, whether any residual is at 3 (must match the vector), highest residual, non-contradictory pass/fail/pending status, parity with the latest `NN-evolver.md`, and the next heuristic research direction.
- Hard Constraint Gate: whether non-compensatory hard constraints defining feasible set `F(C)` are satisfied, blocking hard constraints, and non-contradictory pass/fail/pending status matching the latest `NN-evolver.md`.
- Wiki / Graph Index Status.
- Final Report Quality Gate after `report.md` exists (evaluated last in the strict lexicographic hierarchy: `hard constraints > max residual > EVSI stopping net value > calibratable rubric threshold`).
- Optional `decision-state.json`: structured actions, hard & resource/CVaR constraints, scenario loss/utility matrix, residual vector & weights (for augmented Chebyshev $\Psi_{\mathrm{aug}}$ and weight-perturbation bounds), candidate `research_moves` and coupled `joint_moves` (`evsi`, `cost`, `time_cost`), optional `candidate_columns` (primal pricing oracle), `adversarial_cuts` (dual separating cuts), `trust_region` step-acceptance checks, `proximal_pivot` margins, and rubric subscores verified deterministically by `survey_round.py compute-state` and cross-checked as exogenous bilevel invariants during `check` / `check-final`.

`Continuation Status` must distinguish real blockers from transient host/tool
approval. Use `Workflow State: awaiting_tool_approval` only while an actual tool
approval is pending, and include `Pending Approval:` plus `Resume Action:`. Once
approval is granted, resume that action immediately and move the state back to
the active stage; do not leave the survey parked at approval.

The workflow state must also match the latest gate: `continuing_round` after
`Keep`, `Narrow`, or `Pivot`; `ready_to_finalize` after `Final` or `Kill` before
`report.md` exists; `final_report_draft` while a final report exists but still
needs final checks; and `final` only for delivery-ready surveys with
`Resume Action: none`.

## Final Report

`report.md` is the final standalone deliverable. Its body should read as a
human decision memo, while dense audit material belongs in appendices.

The readable body should contain:

- Executive summary with the answer, confidence, key reason, strongest caveat, and next action.
- Framework dimension sections: each effective framework dimension from `index.md` / `00-brief.md` gets a readable body section before appendices. These sections are derived from the current Framework Contract, not from a rigid industry template. They may be top-level chapters or nested under the narrative / decision logic when that reads better, but each dimension needs substantive analysis, not only a checklist mention.
- Main narrative: the situation, why it matters, what changed across rounds, and why the conclusion follows.
- Decision logic: reasoning chain, tradeoffs, and why alternatives were rejected.
- Final recommendation: who should act, who should wait, conditions, and confidence.
- What could change the conclusion: upgrade, downgrade, pivot, or kill triggers.
- Next actions with concrete steps, monitoring metrics, stop/continue triggers, and owner/timeframe where useful.
- Limits of the report: missing data, uncertainty, freshness, and external validation needs.

Appendices should contain:

- Evidence/source appendix with a `Decision-Critical Claims` mapping: decisive claims, status, source titles, URLs, dates checked, and confidence notes. Summarize decisive evidence and keep full registry detail in JSONL.
- Method and source quality, including source scope, local files read, external-search rationale, search tools used, source types, confidence rules, fallback notes, Framework Profile Router choices, Evidence Contract coverage, and companion-routing notes.
- Red-team notes with strongest objections, substitutes, kill criteria, and falsification tests.
- Options or scenarios with pros, cons, trigger conditions, and expected implications.
- Source notes with source inventory, dates checked, URLs, and companion/wiki/indexing notes.

Keep final report citations standalone. Use source titles, Markdown links,
footnotes, URLs, or an appendix reference list in `report.md`; reserve `C*` and
`E*` registry IDs for working artifacts and JSONL registries. Every registered
source URL used by supported, partial, or contested decision-critical claims
should appear in the final report appendix so the reader can audit the report
without opening JSONL files.

For round artifacts, do not fill every framework dimension with boilerplate just
to satisfy the shape. The active round should expand the dimensions tied to the
target residual and any veto dimensions. Dimensions with no new evidence may be
listed as `Deferred dimensions:` or `Unchanged dimensions:` with a short reason.

## Adaptive Research Framework

The Adaptive Research Framework is a routing layer, not a replacement for the
staged workflow. It should be visible in `00-brief.md` and carried through the
round artifacts as the current framework state.

`00-brief.md` should record:

- Framework Profile Router: primary decision archetype, secondary archetypes,
  selected lens packs, domain hints, profiles considered but rejected, and why
  the selected profile fits the real decision.
- Framework Contract: active dimensions, veto dimensions, intentionally
  deferred or out-of-scope dimensions, chapter weights, and why each dimension
  affects the action recommendation.
- Evidence Contract: minimum direct evidence by dimension, preferred source
  types by dimension, disconfirming evidence by dimension, evidence that cannot
  substitute for direct proof, and the weakest expected evidence area.

Use decision archetypes such as product opportunity, market entry,
competitor/positioning analysis, technical feasibility, open-source adoption,
adoption/procurement, investment/diligence, policy/trust risk, or a custom
archetype. Industry/domain hints may raise the evidence standard or add veto
dimensions, but they must not become rigid industry templates.

If evidence shows the original profile is wrong, record the change in
`index.md` under Framework Refinement Log with the evidence trigger and a note
that the original question/core is preserved. A profile refinement is valid only
when it follows from evidence, residuals, red-team critique, or hard constraints.

## Source Scope

Source Scope is a soft source-boundary convention that sits inside the Adaptive
Research Framework. It does not replace the common staged workflow, evidence
registry, current-source search rule, or residual gates.

Use one of four modes:

- `local-only`: only user-specified local files/folders and generated survey
  artifacts may support the conclusion; no Tavily, web search, browser web
  search, or web fetch for external sources.
- `local-first`: read user-specified local files first, then use external
  discovery only for current facts, missing primary evidence, contradiction
  checks, or explicit verification.
- `current-first`: use current primary sources first for fast-changing facts,
  while still reading named local files before synthesis.
- `open`: normal source hierarchy and current-source workflow.

Record the selected mode in `00-brief.md` under the Research Framework /
Evidence Contract. In `NN-evidence-plan.md`, the Source Plan should name the
local files to read first and explain whether external discovery is allowed. In
`NN-research.md`, Data Quality Notes should include `Source Scope`,
`Local Files Read`, `Current Source Discovery`, and `External Search Rationale`
before the existing search-tool and third-party-content notes.

Tool order is not source authority. Local files have highest context priority
when the user names them. Official/current primary sources have highest fact
authority for fast-changing claims. Tavily and built-in web search are discovery
tools; web fetch, browser reading, PDF extraction, and local file reading are
source readers/verifiers.

## Quick Mode

For quick mode, a single `NN-round.md` can replace the split artifacts when it
contains the same essential thinking:

- research question
- evidence plan
- evidence and sources
- brainstorming checkpoint
- red-team challenge
- synthesis
- raw decision: first non-empty decision line must be exactly `Keep`, `Narrow`, `Pivot`, `Kill`, or `Final`
- stopping gate: residual vector, whether any residual is at `3`, VOI vs cost, hard constraints, and blocking hard constraints
- next step

Use quick mode for low-stakes triage. For investment, legal, medical, security,
production, or major business commitment decisions, use standard or deep mode
before final delivery.
