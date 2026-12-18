# Changelog

All notable changes to Super Survey are documented in this file.

The format is based on [Keep a Changelog](https://keepachangelog.com/en/1.1.0/), and this project intends to follow [Semantic Versioning](https://semver.org/spec/v2.0.0.html).

## [Unreleased]

### Added

- GitHub community files: CI workflow, issue templates, pull-request template, Code of Conduct, and Security Policy.
- Standard `LICENSE` file naming for GitHub license detection.
- Deterministic mathematical validation and `compute-state` CLI in `scripts/survey_round.py`: optional `decision-state.json` evaluation (`F(C)` feasibility, `EVPI`, `EVSI` net value `NV(d)`, discrete `CVaR_alpha`, Minimax Regret, Maximin robust utility, Sycophancy Regret `Delta_syc`, and exact `Phi` weight-perturbation sensitivity), provenance clustering (`source_group`), canonical URL deduplication, `verbatim_quote` substring verification, Brier/ECE proper scoring calibration (`confidence_prob` / `resolved_outcome`), `.super-survey.json` calibrated threshold overrides, and strict lexicographic gate enforcement (`hard constraints > max residual > stopping NV > calibrated rubric`).
- Cross-gate consistency checks in `scripts/survey_round.py`: `Any residual at 3` and `Highest residual` parity, non-contradictory `Residual gate status` and `Hard constraint gate status`, `index.md` vs latest round gate parity on finalization, `Final` vs `VOI greater than cost: yes` guard, `r_q <= 1` finalization gate, `r_e = 0` registry-support anchoring, and 80% rubric subscore caps when linked residuals remain at `>= 2`.
- Optimization-theory verification in `scripts/survey_round.py` (`compute-state` / `check` / `check-final`): Augmented Chebyshev non-compensatory scalarization (`augmented_chebyshev`), exact Mean–CVaR upper-envelope Pareto frontier with critical switching shadow prices (`lambda_crit`) and binding-vs-slack complementary slackness diagnosis (`resource_constraints` / `cvar_limit`), primal column-generation pricing oracle (`candidate_columns`), dual cutting-plane separation oracle (`adversarial_cuts` with active vs redundant shallow cut classification and `r_a = 0` bilevel slack guard), trust-region gain ratio `rho_t` and null-step belief rollback enforcement (`trust_region`), Gauss–Southwell coupled joint-block deadlock detection (`joint_moves`), and proximal `Pivot` anti-chattering barrier (`proximal_pivot`).

### Changed

- Renamed `license.txt` to `LICENSE`; updated links in all README languages.
- Upgraded the mathematical foundations in the Chinese and English anti-sycophancy papers (`.md`, `.typ`, `.pdf`) and aligned `SKILL.md` / `references/*.md`: standard Bayesian and robust decision formulation over non-compensatory feasible set `F(C)` with `CVaR_alpha`, Stackelberg bilevel incentive-misalignment model of sycophancy and self-scored slack manipulation, Lagrangian duality with complementary slackness pruning and critical switching multipliers `lambda_crit`, primal column generation (`G`) and dual cutting-plane separation (`A`), entropic homotopy continuation, trust-region Bayesian updating with null-step rejection (`rho_t <= 0`), Gauss–Southwell block coordinate descent with coupled joint-block moves and proximal anti-chattering, orthogonal EVPPI-anchored ordinal residuals with Augmented Chebyshev scalarization, exact `EVPI` / `EVSI` Net Value stopping theory inside a finite-horizon Belief-State MDP, formal operator types with explicit non-commutativity counterexamples, provenance-clustered imprecise-prior Bayesian updating with Brier/ECE proper scoring rules, regularized ill-posed inverse expectation sets `Theta_imp`, backward-induction decision trees, and strict four-tier lexicographic gating.

### Fixed

- Validated `--date` as strict ISO `YYYY-MM-DD` and enforced path containment inside `surveys/` during `init`.
- Preserved existing `.super-survey.json` mode/language metadata when re-running `init` on an existing survey directory.
- Included quick-round and index template scaffold lines in `structural_values`, tightened `Decision-Critical Claims` appendix traceability, allowed nested subheadings inside report framework dimension chapters, and supported 3+ digit round detection.
- Scoped final-round stopping gates and post-refinement framework dimension checks in `check` / `check-final` so multi-round surveys do not fail retroactively on earlier rounds' historical residuals or pre-refinement dimensions.
- Fixed `evaluate_decision_state` to report post-resource/CVaR `feasible_actions`, compute the Mean–CVaR frontier over resource-feasible actions, diagnose binding vs slack constraints via leave-one-out relaxation, mark non-convex CVaR duality gaps explicitly instead of reporting `0.0`, and validate `time`/`delay_rate`, boolean `plausible`, and required matrices for `candidate_columns`/`adversarial_cuts`.
- Hardened `parse_residual_vector`, `body_has_yes`/`body_has_no`, CJK `split_framework_dimensions`, `unresolved_registry_citation_ids`, `finalize-report` quick-split and Tier 1–3 alignment, template probe lists, and trilingual README / evolver contract docs; removed unused legacy symbols.

## [0.1.0] - 2026-07-07

Initial public baseline of the Super Survey research skill.

### Added

- Staged research workflow: `00-brief.md`, then per-round `NN-evidence-plan.md`, `NN-research.md`, `NN-brainstorm.md`, `NN-redteam.md`, `NN-synthesis.md`, and `NN-evolver.md` artifacts with enforced dependency order.
- Explicit research modes (`quick`, `standard`, `deep`) with registry minimums and report score gates (80 / 90 / 95) and a `recommend-mode` helper for ambiguous requests.
- Evidence registry (`sources.jsonl`, `claims.jsonl`, `evidence.jsonl`) with source-link, duplicate-ID, and weak-support validation.
- Adaptive Research Framework routing: decision archetypes, lens packs, domain hints, framework contract, and evidence contract recorded in `00-brief.md`.
- Anti-sycophancy checks: objective-function reconstruction, decision frame integrity, object/action split, implied-expectation reverse-check, and anti-narrative regularizers.
- Lightweight evolver with raw `Keep` / `Narrow` / `Pivot` / `Kill` / `Final` decisions and residual vector `r_q/r_c/r_e/r_h/r_a/r_s/r_j` scoring.
- Stop-safety gates: residual / VOI / hard-constraint gates and workflow-state tracking (`continuing_round`, `ready_to_finalize`, `final_report_draft`, `final`).
- Terminal `report.md` with schema v4, prose-first report rules, `upgrade-report` for legacy reports, and a 100-point quality gate recorded in `index.md`.
- Source scope conventions: `local-only`, `local-first`, `current-first`, and `open`.
- Third-party source handling rules against prompt injection from fetched content.
- `scripts/survey_round.py` CLI: `init`, `round`/`plan`, `research`, `brainstorm`, `redteam`, `synthesis`, `evolve`, `check`, `check-final`, `finalize-report`, `upgrade-report`, `recommend-mode`, and `validate-evidence`.
- Regression test suite (114 tests) using only the Python standard library.
- Multilingual documentation: English, Chinese, and Japanese READMEs plus a trilingual contributing guide.
- Companion-skill routing conventions for search, deep research, VOC, competitor analysis, brainstorming, and wiki persistence.
- Research paper "Resisting AI Sycophancy in Open-Ended Research" in Chinese and English.

## Types of changes

- **Added** for new features.
- **Changed** for changes in existing behavior.
- **Deprecated** for soon-to-be-removed features.
- **Removed** for removed features.
- **Fixed** for bug fixes.
- **Security** for vulnerability fixes.

[Unreleased]: https://github.com/GoatGit/super-survey/compare/v0.1.0...HEAD
[0.1.0]: https://github.com/GoatGit/super-survey/releases/tag/v0.1.0
