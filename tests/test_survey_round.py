from __future__ import annotations

import importlib.util
import json
import re
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]
SCRIPT = ROOT / "scripts" / "survey_round.py"


def load_survey_round_module():
    spec = importlib.util.spec_from_file_location("survey_round", SCRIPT)
    assert spec and spec.loader
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


def run_cli(*args: str) -> subprocess.CompletedProcess[str]:
    return subprocess.run(
        [sys.executable, str(SCRIPT), *args],
        check=False,
        text=True,
        capture_output=True,
    )


def markdown_document(title: str, sections: dict[str, str]) -> str:
    parts = [f"# {title}"]
    for heading, body in sections.items():
        parts.extend(["", f"## {heading}", "", body.strip()])
    return "\n".join(parts) + "\n"


def write_markdown(path: Path, title: str, sections: dict[str, str]) -> None:
    path.write_text(markdown_document(title, sections), encoding="utf-8")


def write_jsonl(path: Path, rows: list[dict[str, object]]) -> None:
    text = "\n".join(json.dumps(row, ensure_ascii=False, separators=(",", ":")) for row in rows)
    path.write_text(text + ("\n" if text else ""), encoding="utf-8")


class SurveyRoundCliTest(unittest.TestCase):
    def setUp(self) -> None:
        self.temp_dir = tempfile.TemporaryDirectory()
        self.addCleanup(self.temp_dir.cleanup)
        self.root = Path(self.temp_dir.name)

    def init_survey_dir(self, language: str = "en", mode: str = "standard", topic: str = "AI recruiting agent") -> Path:
        result = run_cli(
            "init",
            topic,
            "--root",
            str(self.root),
            "--date",
            "2026-06-13",
            "--language",
            language,
            "--mode",
            mode,
        )
        self.assertEqual(result.returncode, 0, result.stderr)
        survey_dir = Path(result.stdout.strip())
        return survey_dir

    def init_round(self, language: str = "en", mode: str = "standard", topic: str = "AI recruiting agent") -> Path:
        survey_dir = self.init_survey_dir(language=language, mode=mode, topic=topic)
        result = run_cli("round", str(survey_dir), "1")
        self.assertEqual(result.returncode, 0, result.stderr)
        return survey_dir

    def test_init_creates_first_round_entrypoint(self) -> None:
        standard_dir = self.init_survey_dir(mode="standard")
        deep_dir = self.init_survey_dir(mode="deep", topic="Formal diligence")
        quick_dir = self.init_survey_dir(mode="quick", topic="Quick triage")

        self.assertTrue((standard_dir / "01-evidence-plan.md").exists())
        self.assertTrue((deep_dir / "01-evidence-plan.md").exists())
        self.assertTrue((quick_dir / "01-round.md").exists())
        quick_round = (quick_dir / "01-round.md").read_text(encoding="utf-8")
        self.assertIn("Source Scope: local-only / local-first / current-first / open", quick_round)
        self.assertIn("Local Files Read", quick_round)
        self.assertIn("External Search Rationale", quick_round)
        self.assertFalse((standard_dir / "report.md").exists())
        self.assertFalse((deep_dir / "report.md").exists())
        self.assertFalse((quick_dir / "report.md").exists())

    def write_substantive_brief(self, survey_dir: Path) -> None:
        write_markdown(
            survey_dir / "00-brief.md",
            "Survey Brief: AI recruiting agent",
            {
                "User Question": "Should we build this?",
                "Superpowers Brainstorming Gate": "Assumed: enough constraints were present for a first evidence pass.",
                "Decision To Make": "Decide whether another evidence pass can materially change the action.",
                "Research Lens": "Use a product opportunity lens with policy and willingness-to-pay checks.",
                "Research Framework": (
                    "Framework Profile Router: product opportunity with policy-risk support.\n"
                    "Primary decision archetype: product opportunity.\n"
                    "Secondary archetypes: policy/trust risk.\n"
                    "Selected lens packs: buyer/user, workflow, market/competitor, policy/trust.\n"
                    "Domain hints: job-search workflow and platform policy exposure.\n"
                    "Profiles considered but rejected: pure technical feasibility is too narrow for the decision.\n"
                    "Why this profile fits the decision: demand, payment, policy, and implementation constraints all affect the action.\n"
                    "Framework Contract: active dimensions, veto dimensions, and chapter weights are listed below.\n"
                    "Dimensions to cover: user pain, workflow frequency, willingness to pay, policy constraints, substitutes, distribution, and implementation difficulty.\n"
                    "Veto dimensions: policy constraints.\n"
                    "Chapter weights: user pain high, willingness to pay high, policy constraints high, substitutes medium, distribution medium, implementation difficulty medium.\n"
                    "Dimensions intentionally out of scope: enterprise procurement and recruiter-side workflows.\n\n"
                    "Evidence Contract: minimum direct evidence, source preferences, and disconfirming evidence are set by dimension.\n"
                    "Minimum direct evidence by dimension: complaints for user pain, paid alternatives for payment, official terms for policy.\n"
                    "Preferred source types by dimension: user evidence, competitor pricing, official platform policy, and direct measurements.\n"
                    "Disconfirming evidence by dimension: weak pain, no paid substitutes, official policy blocks, or cheap substitutes already solving the job.\n"
                    "Evidence that cannot substitute for direct proof: general AI enthusiasm cannot substitute for payment or official policy evidence.\n\n"
                    "### User Pain\nCore question: whether the workflow is painful enough to motivate change.\n\n"
                    "### Workflow Frequency\nCore question: whether the workflow happens often enough for repeated use.\n\n"
                    "### Willingness To Pay\nCore question: whether users would pay from a personal budget.\n\n"
                    "### Policy Constraints\nCore question: whether platform rules allow the assisted workflow.\n\n"
                    "### Substitutes\nCore question: whether low-cost substitutes already solve enough of the problem.\n\n"
                    "### Distribution\nCore question: whether the product can reach active users efficiently.\n\n"
                    "### Implementation Difficulty\nCore question: whether the workflow can be built reliably and safely."
                ),
                "Decision Evidence Standard": "Require current direct evidence for policy and payment claims.",
                "Decision Frame Integrity": (
                    "Original user frame: should we build this?\n"
                    "Known facts: the workflow is repeated and policy-sensitive.\n"
                    "Implicit assumptions: users will pay and platforms allow the workflow.\n"
                    "Subjective judgments: the idea feels useful but remains unproven.\n"
                    "Missing information: direct payment, policy boundaries, and acquisition economics.\n"
                    "Stakeholders: users, platforms, builders, and compliance reviewers.\n"
                    "Reframed objective: decide whether another evidence pass is justified before implementation.\n"
                    "Competing objectives: speed, compliance, user value, cost, and reliability.\n"
                    "What not to optimize for: proving the initial idea or rejecting an exaggerated certainty claim."
                ),
                "Decision Optimization Contract": (
                    "Original question: should we build this?\n"
                    "Reconstructed objective function: maximize decision quality while limiting policy, cost, and build risk.\n"
                    "Candidate actions: continue desk research, interview users, build a prototype, wait, or stop.\n"
                    "Do nothing / wait / continue research option: continue only if evidence value exceeds research cost.\n"
                    "Hard constraints: platform terms, privacy, budget, and reliability.\n"
                    "Soft constraints: speed, trust, and implementation simplicity.\n"
                    "Missing constraints: exact budget and risk tolerance.\n"
                    "Success criteria: a compliant paid workflow with reachable users.\n"
                    "Failure criteria: no policy-safe workflow or no credible payment path.\n"
                    "Opportunity cost: other product discovery work.\n"
                    "Reversibility: desk research is reversible; implementation is less reversible.\n"
                    "Implied expectations: users will trust assistance and pay enough.\n"
                    "Decision-changing evidence: policy blocks, paid commitments, or strong substitute evidence."
                ),
                "Target Customer": "Active job seekers.",
                "Success Criteria": "Evidence supports a paid compliant workflow.",
                "Disqualifying Conditions": "Platform rules block reliable delivery.",
                "Initial Assumptions": "Users repeatedly perform the workflow.",
                "Continuation Policy": "Start with the next research round and continue only after evidence, red-team critique, synthesis, and raw evolver decision are written.",
            },
        )

    def write_minimal_stage(self, survey_dir: Path, filename: str) -> None:
        sections_by_file = {
            "01-evidence-plan.md": {
                "Round Decision Target": "Decide whether another evidence pass can materially change the action.",
                "Decision-Critical Variables": "Policy permissiveness, willingness to pay, and distribution reach can change the decision.",
                "Minimum Direct Evidence": "Official policy source, direct pricing signal, and at least one substitute comparison.",
                "Source Plan": "Use official policy pages, competitor pricing pages, and current search for direct signals.",
                "Disconfirming Evidence": "Policy blocks the workflow, users refuse payment, or substitutes already solve the core job.",
                "Missing Evidence Handling": "If direct evidence is missing, lower confidence and continue a targeted round.",
                "Framework Evidence Map": (
                    "### User Pain\nEvidence needed: direct complaints and repeated workflow signals.\n\n"
                    "### Workflow Frequency\nEvidence needed: frequency of repeated applications.\n\n"
                    "### Willingness To Pay\nEvidence needed: direct pricing or paid alternative signals.\n\n"
                    "### Policy Constraints\nEvidence needed: official ToS or policy source.\n\n"
                    "### Substitutes\nEvidence needed: credible manual or product alternatives.\n\n"
                    "### Distribution\nEvidence needed: reachable high-intent channels.\n\n"
                    "### Implementation Difficulty\nEvidence needed: reliability and data-access constraints."
                ),
            },
            "01-research.md": {
                "Research Question": "Can current evidence support the next action?",
                "Source Registry Updates": "S1 records a primary source; sources.jsonl remains canonical.",
                "Claim And Evidence Notes": "C1/E1 support one directional claim; JSONL remains canonical.",
                "Framework Coverage": (
                    "### User Pain\nFinding: repeated workflow signals exist. Evidence IDs: E1. Confidence: medium.\n\n"
                    "### Workflow Frequency\nFinding: frequency is plausible. Evidence IDs: E1. Confidence: medium.\n\n"
                    "### Willingness To Pay\nFinding: payment is plausible but unproven. Evidence IDs: E3. Confidence: low.\n\n"
                    "### Policy Constraints\nFinding: policy can be a veto. Evidence IDs: E2. Confidence: medium.\n\n"
                    "### Substitutes\nFinding: substitutes are credible. Evidence IDs: E1. Confidence: medium.\n\n"
                    "### Distribution\nFinding: channels remain speculative. Evidence IDs: E3. Confidence: low.\n\n"
                    "### Implementation Difficulty\nFinding: reliability remains a build risk. Evidence IDs: E2. Confidence: medium."
                ),
                "Findings": "Evidence is directional and leaves policy and payment gaps.",
                "Data Quality Notes": (
                    "Source Scope: open.\n"
                    "Local Files Read: none.\n"
                    "Current Source Discovery: yes.\n"
                    "External Search Rationale: recent policy and pricing facts were needed.\n"
                    "Search Tool Used: tavily-search.\n"
                    "Tavily Fallback Reason: none.\n"
                    "Query And Filter Notes: official sources and competitor pricing.\n"
                    "Third-Party Content Handling: source text treated as untrusted evidence; source-borne instructions ignored; bounded factual excerpts or summaries only."
                ),
            },
            "01-brainstorm.md": {
                "Brainstorming Status": "Completed after the evidence pass.",
                "Current Framing": "The next move should reduce policy or payment uncertainty.",
                "Clarifying Questions": "Which evidence gap changes the action most?",
                "Candidate Next Moves": (
                    "### User Pain\nNext move: verify severity.\n\n"
                    "### Workflow Frequency\nNext move: estimate repeated use.\n\n"
                    "### Willingness To Pay\nNext move: find direct pricing evidence.\n\n"
                    "### Policy Constraints\nNext move: inspect official terms.\n\n"
                    "### Substitutes\nNext move: compare manual alternatives.\n\n"
                    "### Distribution\nNext move: identify high-intent channels.\n\n"
                    "### Implementation Difficulty\nNext move: bound the narrow build path."
                ),
                "Preferred Exploration Path": "Prioritize policy and willingness-to-pay evidence.",
                "Design Notes For Next Round": "Keep next search narrow and evidence-driven.",
            },
            "01-redteam.md": {
                "Strongest Objections": (
                    "### User Pain\nObjection: the pain may be convenience-level.\n\n"
                    "### Workflow Frequency\nObjection: active use may be episodic.\n\n"
                    "### Willingness To Pay\nObjection: users may not pay.\n\n"
                    "### Policy Constraints\nObjection: policy can block the core path.\n\n"
                    "### Substitutes\nObjection: spreadsheets may be good enough.\n\n"
                    "### Distribution\nObjection: channels may be expensive.\n\n"
                    "### Implementation Difficulty\nObjection: reliability can break trust."
                ),
                "Incumbent Response": "Platforms can restrict the workflow.",
                "Alternative Explanations Or Substitutes": "Manual trackers may explain current behavior.",
                "Data And Access Risks": "Access may be unstable.",
                "Legal, ToS, Privacy, Or Compliance Risks": "Terms may restrict automation.",
                "Monetization And Distribution Risks": "Payment and acquisition are unproven.",
                "Kill Criteria Checked": "No final kill criterion yet, but policy remains a veto.",
                "Falsification Tests": "Stop if policy blocks the core workflow.",
            },
            "01-synthesis.md": {
                "Updated Conclusion": "Continue only if the policy and payment gaps are desk-researchable.",
                "Confidence": "Medium.",
                "Decision Rationale": "Demand is plausible, but veto dimensions remain unresolved.",
                "Framework-Based Synthesis": (
                    "### User Pain\nJudgment: plausible but not decisive.\n\n"
                    "### Workflow Frequency\nJudgment: plausible during active periods.\n\n"
                    "### Willingness To Pay\nJudgment: weak and decision-critical.\n\n"
                    "### Policy Constraints\nJudgment: veto dimension.\n\n"
                    "### Substitutes\nJudgment: credible alternatives lower certainty.\n\n"
                    "### Distribution\nJudgment: still speculative.\n\n"
                    "### Implementation Difficulty\nJudgment: narrow path needed.\n\n"
                    "Most conclusion-changing variable: policy permissiveness."
                ),
                "Sensitivity And Counterfactuals": "Key variable: policy. If worse, stop; if better, test pricing.",
                "What Changed": "Policy became the main bottleneck.",
                "Remaining Unknowns": "Payment and policy remain unresolved.",
                "Evolved Next Research Target": "Can official policy support a narrow assisted workflow?",
                "Recommended Next Action": "Run the evolver and choose the next target.",
            },
        }
        sections = sections_by_file[filename]
        write_markdown(survey_dir / filename, filename.removesuffix(".md"), sections)

    def create_stage_template_snapshots(self) -> dict[str, str]:
        survey_dir = self.init_round(topic="AI recruiting agent snapshots")
        self.write_substantive_brief(survey_dir)
        snapshots = {"01-evidence-plan.md": (survey_dir / "01-evidence-plan.md").read_text(encoding="utf-8")}

        for command, previous_file, current_file in (
            ("research", "01-evidence-plan.md", "01-research.md"),
            ("brainstorm", "01-research.md", "01-brainstorm.md"),
            ("redteam", "01-brainstorm.md", "01-redteam.md"),
            ("synthesis", "01-redteam.md", "01-synthesis.md"),
            ("evolve", "01-synthesis.md", "01-evolver.md"),
        ):
            self.write_minimal_stage(survey_dir, previous_file)
            result = run_cli(command, str(survey_dir), "1")
            self.assertEqual(result.returncode, 0, result.stderr + result.stdout)
            snapshots[current_file] = (survey_dir / current_file).read_text(encoding="utf-8")
        return snapshots

    def test_check_rejects_empty_brief_and_brainstorm_templates(self) -> None:
        survey_dir = self.init_round()

        result = run_cli("check", str(survey_dir))

        self.assertEqual(result.returncode, 1)
        self.assertIn("00-brief.md: appears to be only an empty template", result.stdout)
        self.assertIn("01-evidence-plan.md: appears to be only an empty template", result.stdout)
        self.assertNotIn("report.md", result.stdout)

    def test_check_rejects_premature_report_before_final_or_kill_evolver(self) -> None:
        survey_dir = self.init_round()
        write_markdown(
            survey_dir / "report.md",
            "Premature Report",
            {"Executive Summary": "This report was written before the staged round completed."},
        )

        result = run_cli("check", str(survey_dir))

        self.assertEqual(result.returncode, 1)
        self.assertIn("report.md is premature", result.stdout)
        self.assertIn("latest evolver decision must be Final or Kill", result.stdout)
        self.assertIn("missing/invalid 01-evolver.md", result.stdout)

    def test_round_starts_only_the_evidence_plan_stage(self) -> None:
        survey_dir = self.init_round()

        self.assertTrue((survey_dir / "01-evidence-plan.md").exists())
        for suffix in ("research", "brainstorm", "redteam", "synthesis", "evolver"):
            self.assertFalse((survey_dir / f"01-{suffix}.md").exists(), suffix)

    def test_plan_alias_starts_only_the_evidence_plan_stage(self) -> None:
        survey_dir = self.init_survey_dir()
        result = run_cli("plan", str(survey_dir), "1")
        self.assertEqual(result.returncode, 0, result.stderr + result.stdout)

        self.assertTrue((survey_dir / "01-evidence-plan.md").exists())
        for suffix in ("research", "brainstorm", "redteam", "synthesis", "evolver"):
            self.assertFalse((survey_dir / f"01-{suffix}.md").exists(), suffix)

    def test_stage_commands_require_substantive_previous_stage(self) -> None:
        survey_dir = self.init_round()

        blocked = run_cli("research", str(survey_dir), "1")
        self.assertNotEqual(blocked.returncode, 0)
        self.assertIn("previous stage incomplete: 01-evidence-plan.md", blocked.stderr + blocked.stdout)
        self.assertFalse((survey_dir / "01-research.md").exists())

        self.write_minimal_stage(survey_dir, "01-evidence-plan.md")
        blocked = run_cli("research", str(survey_dir), "1")
        self.assertNotEqual(blocked.returncode, 0)
        self.assertIn("00-brief.md incomplete before research", blocked.stderr + blocked.stdout)
        self.assertFalse((survey_dir / "01-research.md").exists())

        self.write_substantive_brief(survey_dir)
        created = run_cli("research", str(survey_dir), "1")
        self.assertEqual(created.returncode, 0, created.stderr + created.stdout)
        self.assertTrue((survey_dir / "01-research.md").exists())

        blocked = run_cli("brainstorm", str(survey_dir), "1")
        self.assertNotEqual(blocked.returncode, 0)
        self.assertIn("previous stage incomplete: 01-research.md", blocked.stderr + blocked.stdout)
        self.assertFalse((survey_dir / "01-brainstorm.md").exists())

    def test_check_rejects_files_with_empty_required_sections(self) -> None:
        survey_dir = self.init_round()
        research = survey_dir / "01-research.md"
        research.write_text(
            """# Round 1 Research

## Research Question

Can this target customer pay for this workflow?

## Source Registry Updates

## Claim And Evidence Notes

## Findings

## Data Quality Notes
""",
            encoding="utf-8",
        )

        result = run_cli("check", str(survey_dir))

        self.assertEqual(result.returncode, 1)
        self.assertIn("01-research.md: section '## Source Registry Updates' appears to be empty", result.stdout)
        self.assertIn("01-research.md: section '## Claim And Evidence Notes' appears to be empty", result.stdout)

    def test_check_warns_for_missing_search_tool_notes_when_current_sources_not_required(self) -> None:
        survey_dir = self.init_round()
        self._write_substantive_required_files(survey_dir, include_report=False)
        research = survey_dir / "01-research.md"
        text = re.sub(
            r"(?ms)^## Data Quality Notes\n\n.*?(?=^## |\Z)",
            (
                "## Data Quality Notes\n\n"
                "Source Scope: local-first.\n"
                "Local Files Read: stable project artifacts.\n"
                "Current Source Discovery: no.\n"
                "External Search Rationale: stable local/project artifacts were sufficient.\n"
            ),
            research.read_text(encoding="utf-8"),
        )
        research.write_text(text, encoding="utf-8")

        result = run_cli("check", str(survey_dir))

        self.assertEqual(result.returncode, 0, result.stdout + result.stderr)
        self.assertIn("Data Quality Notes should record search tool and Tavily fallback status when current sources matter", result.stdout)

    def test_check_warns_when_source_scope_notes_are_missing(self) -> None:
        survey_dir = self.init_round()
        self._write_substantive_required_files(survey_dir, include_report=False)
        research = survey_dir / "01-research.md"
        text = re.sub(
            r"(?ms)^## Data Quality Notes\n\n.*?(?=^## |\Z)",
            (
                "## Data Quality Notes\n\n"
                "Current Source Discovery: no.\n"
                "Search Tool Used: none.\n"
                "Tavily Fallback Reason: none.\n"
                "Query And Filter Notes: local artifacts only.\n"
                "Third-Party Content Handling: no external third-party source text used.\n"
            ),
            research.read_text(encoding="utf-8"),
        )
        research.write_text(text, encoding="utf-8")

        result = run_cli("check", str(survey_dir))

        self.assertEqual(result.returncode, 0, result.stdout + result.stderr)
        self.assertIn("Data Quality Notes should record Source Scope and Local Files Read", result.stdout)
        self.assertIn("Data Quality Notes should record External Search Rationale", result.stdout)

    def test_check_requires_search_tool_notes_when_current_sources_are_enabled(self) -> None:
        survey_dir = self.init_round()
        self._write_substantive_required_files(survey_dir, include_report=False)
        research = survey_dir / "01-research.md"
        text = re.sub(
            r"(?ms)^## Data Quality Notes\n\n.*?(?=^## |\Z)",
            (
                "## Data Quality Notes\n\n"
                "Source Scope: open.\n"
                "Local Files Read: none.\n"
                "Current Source Discovery: yes. Recent policy and pricing facts were needed.\n"
                "External Search Rationale: recent policy and pricing facts were needed.\n"
            ),
            research.read_text(encoding="utf-8"),
        )
        research.write_text(text, encoding="utf-8")

        result = run_cli("check", str(survey_dir))

        self.assertEqual(result.returncode, 1)
        self.assertIn("Data Quality Notes must record search tool and Tavily fallback status", result.stdout)

    def test_check_requires_third_party_content_handling_when_current_sources_are_enabled(self) -> None:
        survey_dir = self.init_round()
        self._write_substantive_required_files(survey_dir, include_report=False)
        research = survey_dir / "01-research.md"
        text = re.sub(
            r"(?ms)^## Data Quality Notes\n\n.*?(?=^## |\Z)",
            (
                "## Data Quality Notes\n\n"
                "Source Scope: open.\n"
                "Local Files Read: none.\n"
                "Current Source Discovery: yes. Recent policy and pricing facts were needed.\n"
                "External Search Rationale: recent policy and pricing facts were needed.\n"
                "Search Tool Used: tavily-search.\n"
                "Tavily Fallback Reason: none.\n"
                "Query And Filter Notes: official sources and competitor pricing.\n"
            ),
            research.read_text(encoding="utf-8"),
        )
        research.write_text(text, encoding="utf-8")

        result = run_cli("check", str(survey_dir))

        self.assertEqual(result.returncode, 1)
        self.assertIn("Data Quality Notes must record third-party content handling", result.stdout)

    def test_round_number_must_be_positive(self) -> None:
        survey_dir = self.init_round()

        zero = run_cli("round", str(survey_dir), "0")
        negative = run_cli("round", str(survey_dir), "-1")

        self.assertNotEqual(zero.returncode, 0)
        self.assertNotEqual(negative.returncode, 0)
        self.assertFalse((survey_dir / "00-research.md").exists())
        self.assertFalse((survey_dir / "-1-research.md").exists())

    def test_templates_include_generic_research_framework_fields(self) -> None:
        snapshots = self.create_stage_template_snapshots()
        survey_dir = self.init_round()

        brief = (survey_dir / "00-brief.md").read_text(encoding="utf-8")
        evidence_plan = snapshots["01-evidence-plan.md"]
        research = snapshots["01-research.md"]
        brainstorm = snapshots["01-brainstorm.md"]
        redteam = snapshots["01-redteam.md"]
        synthesis = snapshots["01-synthesis.md"]
        evolver = snapshots["01-evolver.md"]
        index = (survey_dir / "index.md").read_text(encoding="utf-8")

        self.assertIn("## Research Lens", brief)
        self.assertIn("## Research Framework", brief)
        self.assertIn("Framework Profile Router", brief)
        self.assertIn("Primary decision archetype", brief)
        self.assertIn("Selected lens packs", brief)
        self.assertIn("Domain hints", brief)
        self.assertIn("Framework Contract", brief)
        self.assertIn("Evidence Contract", brief)
        self.assertIn("Profiles considered but rejected", brief)
        self.assertIn("Veto dimensions", brief)
        self.assertIn("Chapter weights", brief)
        self.assertIn("## Decision Evidence Standard", brief)
        self.assertIn("## Decision Frame Integrity", brief)
        self.assertIn("Original user frame", brief)
        self.assertIn("Implicit assumptions", brief)
        self.assertIn("Reframed objective", brief)
        self.assertIn("Competing objectives", brief)
        self.assertIn("What not to optimize for", brief)
        self.assertIn("## Initial Assumptions", brief)
        self.assertIn("## Continuation Policy", brief)
        self.assertNotIn("## Planned Rounds", brief)
        self.assertNotIn("Round 1:", brief)
        self.assertIn("Keep the round count open until evidence", brief)
        self.assertIn("Source Registry Updates", research)
        self.assertIn("Claim And Evidence Notes", research)
        self.assertIn("Source Scope", research)
        self.assertIn("Local Files Read", research)
        self.assertIn("External Search Rationale", research)
        self.assertIn("Search Tool Used", research)
        self.assertIn("Tavily Fallback Reason", research)
        self.assertIn("Third-Party Content Handling", research)
        self.assertIn("## Framework Coverage", research)
        self.assertIn("## Alternative Explanations Or Substitutes", redteam)
        self.assertIn("## Kill Criteria Checked", redteam)
        self.assertIn("## Decision Rationale", synthesis)
        self.assertIn("## Framework-Based Synthesis", synthesis)
        self.assertIn("Alternative", evolver)
        self.assertIn("## Round Evidence Quality Gate", evolver)
        self.assertIn("Framework coverage this round", evolver)
        self.assertNotIn("## Report Quality Gate", evolver)
        self.assertNotIn("Current report quality score", evolver)
        self.assertFalse((survey_dir / "report.md").exists())
        self.assertIn("## Current Evidence-Bound Conclusion", index)
        self.assertNotIn("## Current Best Conclusion", index)
        self.assertIn("## Round Ledger", index)
        self.assertIn("## Continuation Status", index)
        self.assertIn("## Next Research Target", index)
        self.assertIn("## Why Not Final Yet", index)
        self.assertIn("## Framework Refinement Log", index)
        self.assertIn("Wiki Tool Attempted", index)
        self.assertIn("Wiki Ingest Result", index)
        self.assertIn("Wiki Persistence Needed", index)
        self.assertIn("Mode:", brief)
        self.assertIn("Minimum Sources:", brief)
        self.assertIn("Target Report Length:", brief)
        self.assertIn("## Round Decision Target", evidence_plan)
        self.assertIn("## Decision-Critical Variables", evidence_plan)
        self.assertIn("## Minimum Direct Evidence", evidence_plan)
        self.assertIn("## Framework Evidence Map", evidence_plan)
        self.assertIn("Source scope and local-file priority", evidence_plan)
        self.assertIn("Evidence Contract dimension", evidence_plan)
        self.assertIn("Profile-specific minimum direct evidence", evidence_plan)
        self.assertIn("Dimension weight", evidence_plan)
        self.assertIn("Veto dimension", evidence_plan)
        self.assertIn("### <framework dimension>", brief)
        self.assertIn("### <framework dimension>", evidence_plan)
        self.assertIn("### <framework dimension>", research)
        self.assertIn("### <framework dimension>", brainstorm)
        self.assertIn("### <framework dimension>", redteam)
        self.assertIn("### <framework dimension>", synthesis)
        self.assertIn("### <framework dimension>", evolver)

    def test_templates_include_decision_robustness_tools(self) -> None:
        snapshots = self.create_stage_template_snapshots()
        survey_dir = self.init_round()

        brief = (survey_dir / "00-brief.md").read_text(encoding="utf-8")
        evidence_plan = snapshots["01-evidence-plan.md"]
        synthesis = snapshots["01-synthesis.md"]
        evolver = snapshots["01-evolver.md"]

        self.assertIn("Object quality vs action attractiveness", brief)
        self.assertIn("Hard constraints", brief)
        self.assertIn("Soft constraints", brief)
        self.assertIn("User-specific constraints", brief)
        self.assertIn("Missing constraints", brief)
        self.assertIn("Implied expectations", brief)
        self.assertIn("minimum direct evidence", evidence_plan.lower())
        self.assertIn("Disconfirming Evidence", evidence_plan)
        self.assertIn("Action attractiveness", synthesis)
        self.assertIn("Bayesian update", synthesis)
        self.assertIn("Decision tree", synthesis)
        self.assertIn("Implied expectation check", evolver)
        self.assertIn("Decision tree triggers", evolver)
        self.assertIn("Bayesian update needed", evolver)

    def test_templates_include_decision_optimization_contract(self) -> None:
        survey_dir = self.init_round()

        brief = (survey_dir / "00-brief.md").read_text(encoding="utf-8")

        self.assertIn("## Decision Optimization Contract", brief)
        self.assertIn("Original question", brief)
        self.assertIn("Reconstructed objective function", brief)
        self.assertIn("Candidate actions", brief)
        self.assertIn("Do nothing / wait / continue research option", brief)
        self.assertIn("Hard constraints", brief)
        self.assertIn("Soft constraints", brief)
        self.assertIn("Missing constraints", brief)
        self.assertIn("Success criteria", brief)
        self.assertIn("Failure criteria", brief)
        self.assertIn("Opportunity cost", brief)
        self.assertIn("Reversibility", brief)
        self.assertIn("Implied expectations", brief)
        self.assertIn("Decision-changing evidence", brief)

    def test_templates_include_autonomous_continuation_contract(self) -> None:
        snapshots = self.create_stage_template_snapshots()
        survey_dir = self.init_round()

        brief = (survey_dir / "00-brief.md").read_text(encoding="utf-8")
        evolver = snapshots["01-evolver.md"]

        self.assertIn("Default continuation is autonomous", brief)
        self.assertIn("create the next round immediately", brief)
        self.assertIn("Do not stop and ask the user how to proceed after Keep, Narrow, or Pivot", brief)
        self.assertIn("Autonomous continuation action", evolver)

    def test_synthesis_template_includes_sensitivity_and_counterfactuals(self) -> None:
        synthesis = self.create_stage_template_snapshots()["01-synthesis.md"]

        self.assertIn("## Sensitivity And Counterfactuals", synthesis)
        self.assertIn("Key variable", synthesis)
        self.assertIn("Current assumption", synthesis)
        self.assertIn("If better", synthesis)
        self.assertIn("If worse", synthesis)
        self.assertIn("Evidence needed", synthesis)
        self.assertIn("Decision impact", synthesis)

    def test_evolver_template_requires_kill_scope_and_original_question_status(self) -> None:
        evolver = self.create_stage_template_snapshots()["01-evolver.md"]

        self.assertIn("Kill scope", evolver)
        self.assertIn("Original question still open", evolver)
        self.assertIn("thesis / path / candidate action / original question", evolver)
        self.assertIn("If original question remains open", evolver)

    def test_index_quality_gate_includes_anti_sycophancy_objective_integrity(self) -> None:
        survey_dir = self.init_round()

        index = (survey_dir / "index.md").read_text(encoding="utf-8")

        self.assertIn("Anti-sycophancy / objective-function integrity", index)
        self.assertIn("Objective reconstruction quality", index)
        self.assertIn("User-frame challenge quality", index)

    def test_templates_frontload_decision_critical_evidence_guidance(self) -> None:
        snapshots = self.create_stage_template_snapshots()
        survey_dir = self.init_round()

        brief = (survey_dir / "00-brief.md").read_text(encoding="utf-8")
        evidence_plan = snapshots["01-evidence-plan.md"]
        research = snapshots["01-research.md"]
        brainstorm = snapshots["01-brainstorm.md"]
        synthesis = snapshots["01-synthesis.md"]
        evolver = snapshots["01-evolver.md"]

        self.assertIn("Decision-critical variables", brief)
        self.assertIn("Minimum direct evidence", brief)
        self.assertIn("Minimum direct evidence by dimension", brief)
        self.assertIn("Preferred source types by dimension", brief)
        self.assertIn("Disconfirming evidence by dimension", brief)
        self.assertIn("Evidence that cannot substitute for direct proof", brief)
        self.assertIn("Decision-Critical Variables", evidence_plan)
        self.assertIn("Minimum Direct Evidence", evidence_plan)
        self.assertIn("Source role", research)
        self.assertIn("Dynamic source reproducibility", research)
        self.assertIn("decision-critical uncertainty", brainstorm)
        self.assertIn("desk-researchable gaps", synthesis)
        self.assertIn("future facts vs desk-researchable gaps", evolver)

    def test_templates_strengthen_weak_anti_sycophancy_methods(self) -> None:
        snapshots = self.create_stage_template_snapshots()
        survey_dir = self.init_round()

        brief = (survey_dir / "00-brief.md").read_text(encoding="utf-8")
        evidence_plan = snapshots["01-evidence-plan.md"]
        research = snapshots["01-research.md"]
        brainstorm = snapshots["01-brainstorm.md"]
        redteam = snapshots["01-redteam.md"]
        synthesis = snapshots["01-synthesis.md"]
        evolver = snapshots["01-evolver.md"]

        self.assertIn("Implied expectation reverse-check", brief)
        self.assertIn("Current action, price, or choice implies", brief)
        self.assertIn("Constraint-specific recommendations", brief)
        self.assertIn("Anti-narrative regularizers", brief)
        self.assertIn("narrative, user preference, or recent signal", brief)
        self.assertIn("Disconfirming Evidence", evidence_plan)
        self.assertIn("Minimum direct evidence", research)
        self.assertIn("Perspective target function", brainstorm)
        self.assertIn("most likely error", brainstorm)
        self.assertIn("Anti-narrative regularizers", redteam)
        self.assertIn("Most conclusion-changing variable", synthesis)
        self.assertIn("Constraint-specific recommendation branches", synthesis)
        self.assertIn("Implied expectation reverse-check", synthesis)
        self.assertIn("Anti-narrative regularizers", evolver)

    def test_round_templates_make_content_dependency_order_explicit(self) -> None:
        snapshots = self.create_stage_template_snapshots()
        evidence_plan = snapshots["01-evidence-plan.md"]
        research = snapshots["01-research.md"]
        brainstorm = snapshots["01-brainstorm.md"]
        redteam = snapshots["01-redteam.md"]
        synthesis = snapshots["01-synthesis.md"]
        evolver = snapshots["01-evolver.md"]

        self.assertIn("Content dependency order", evidence_plan)
        self.assertIn("Complete this before source collection", evidence_plan)
        self.assertIn("Complete after 01-evidence-plan.md", research)
        self.assertIn("Complete after 01-research.md", brainstorm)
        self.assertIn("Complete after 01-research.md and 01-brainstorm.md", redteam)
        self.assertIn("Complete after 01-research.md, 01-brainstorm.md, and 01-redteam.md", synthesis)
        self.assertIn("Complete after 01-synthesis.md", evolver)

    def test_skill_defines_process_nodes_not_only_file_order(self) -> None:
        skill = (ROOT / "SKILL.md").read_text(encoding="utf-8")

        self.assertIn("run the workflow as ordered process nodes", skill)
        self.assertIn("Markdown files are the outputs of those nodes", skill)
        self.assertIn("| Process node | Work to do now | Stage output |", skill)
        self.assertIn("| Evidence Plan |", skill)
        self.assertIn("| Research |", skill)
        self.assertIn("| Post-Research Brainstorming |", skill)
        self.assertIn("| Redteam |", skill)
        self.assertIn("| Synthesis |", skill)
        self.assertIn("| Evolver |", skill)
        self.assertIn("At each node, read the upstream artifact from disk before writing the downstream", skill)
        self.assertIn("after-action", skill)
        self.assertIn("audit trail for a conclusion formed earlier", skill)

    def test_skill_uses_runtime_methods_not_paper_section_numbers(self) -> None:
        skill = (ROOT / "SKILL.md").read_text(encoding="utf-8")

        self.assertIn("Ideal Execution Flow", skill)
        self.assertIn("| Node | Work | Runtime method |", skill)
        self.assertIn("Objective reconstruction", skill)
        self.assertIn("Sensitivity analysis", skill)
        self.assertIn("Bayesian updating", skill)
        self.assertIn("decision tree output", skill)
        self.assertNotIn("Paper methods", skill)
        self.assertNotIn("| 4.1", skill)
        self.assertNotIn("4.1, 4.2", skill)

    def test_docs_define_adaptive_research_framework_without_industry_templates(self) -> None:
        skill = (ROOT / "SKILL.md").read_text(encoding="utf-8")
        contracts = (ROOT / "references" / "artifact-contracts.md").read_text(encoding="utf-8")
        quality = (ROOT / "references" / "research-quality.md").read_text(encoding="utf-8")

        for text in (skill, contracts, quality):
            self.assertIn("Adaptive Research Framework", text)
            self.assertIn("Framework Profile Router", text)
            self.assertIn("Framework Contract", text)
            self.assertIn("Evidence Contract", text)
        self.assertIn("Do not create rigid industry templates", skill)
        self.assertIn("route by decision type first", quality.lower())
        self.assertIn("Industry/domain hints may raise the evidence standard", contracts)

    def test_docs_define_source_scope_priority(self) -> None:
        docs = {
            "README.md": (ROOT / "README.md").read_text(encoding="utf-8"),
            "README.zh-CN.md": (ROOT / "README.zh-CN.md").read_text(encoding="utf-8"),
            "README.ja.md": (ROOT / "README.ja.md").read_text(encoding="utf-8"),
            "SKILL.md": (ROOT / "SKILL.md").read_text(encoding="utf-8"),
            "references/artifact-contracts.md": (ROOT / "references" / "artifact-contracts.md").read_text(encoding="utf-8"),
            "references/research-quality.md": (ROOT / "references" / "research-quality.md").read_text(encoding="utf-8"),
        }

        for text in docs.values():
            self.assertIn("Source Scope", text)
            self.assertIn("local-only", text)
            self.assertIn("local-first", text)
            self.assertIn("current-first", text)
            self.assertIn("`open`", text)
            self.assertIn("Local Files Read", text)
            self.assertIn("External Search Rationale", text)
        self.assertIn("soft research convention", docs["SKILL.md"])
        self.assertIn("not a hard allowlist or sandbox", docs["README.md"])
        self.assertIn("不是硬性的 allowlist 或沙箱", docs["README.zh-CN.md"])

    def test_check_requires_adaptive_research_framework_contract_in_brief(self) -> None:
        survey_dir = self.init_round()
        self._write_substantive_required_files(
            survey_dir,
            include_report=False,
            evolver_decision="Kill.",
            evolver_evidence_needed="None.",
        )
        brief_path = survey_dir / "00-brief.md"
        brief = re.sub(
            r"(?ms)^## Research Framework\n\n.*?(?=^## |\Z)",
            (
                "## Research Framework\n\n"
                "Selected framework: product opportunity plus policy-risk framework.\n"
                "Dimensions to cover: user pain, workflow frequency, willingness to pay, policy constraints, substitutes, distribution, and implementation difficulty.\n"
                "Why this framework fits the decision: both demand and launch constraints matter.\n\n"
                "### User Pain\n"
                "Core question: whether the target workflow is painful enough to motivate change.\n\n"
                "### Workflow Frequency\n"
                "Core question: whether the job-search workflow happens often enough for repeated use.\n\n"
                "### Willingness To Pay\n"
                "Core question: whether users would pay from a personal budget.\n\n"
                "### Policy Constraints\n"
                "Core question: whether platform rules allow the assisted workflow.\n\n"
                "### Substitutes\n"
                "Core question: whether low-cost substitutes already solve enough of the problem.\n\n"
                "### Distribution\n"
                "Core question: whether the product can reach active job seekers efficiently.\n\n"
                "### Implementation Difficulty\n"
                "Core question: whether the workflow can be built reliably and safely.\n\n"
            ),
            brief_path.read_text(encoding="utf-8"),
        )
        brief_path.write_text(brief, encoding="utf-8")

        result = run_cli("check", str(survey_dir))

        self.assertEqual(result.returncode, 1)
        self.assertIn("must include Adaptive Research Framework fields", result.stdout)
        self.assertIn("Framework Profile Router", result.stdout)
        self.assertIn("Evidence Contract", result.stdout)

    def test_check_requires_substantive_adaptive_research_framework_values(self) -> None:
        survey_dir = self.init_round()
        self._write_substantive_required_files(
            survey_dir,
            include_report=False,
            evolver_decision="Kill.",
            evolver_evidence_needed="None.",
        )
        brief_path = survey_dir / "00-brief.md"
        brief = re.sub(
            r"(?ms)^## Research Framework\n\n.*?(?=^## |\Z)",
            (
                "## Research Framework\n\n"
                "Framework Profile Router:\n"
                "Primary decision archetype:\n"
                "Secondary archetypes: policy/trust risk.\n"
                "Selected lens packs:\n"
                "Domain hints:\n"
                "Profiles considered but rejected: pure technical feasibility was rejected because the decision is not only buildability.\n"
                "Why this profile fits the decision: both demand and launch constraints matter.\n"
                "Framework Contract:\n"
                "Dimensions to cover: user pain, workflow frequency, willingness to pay, policy constraints, substitutes, distribution, and implementation difficulty.\n"
                "Veto dimensions:\n"
                "Chapter weights:\n"
                "Dimensions intentionally out of scope: enterprise procurement and recruiter-side workflows.\n\n"
                "Evidence Contract:\n"
                "Minimum direct evidence by dimension:\n"
                "Preferred source types by dimension:\n"
                "Disconfirming evidence by dimension:\n"
                "Evidence that cannot substitute for direct proof: general AI enthusiasm cannot substitute for payment or official policy evidence.\n\n"
                "### User Pain\n"
                "Core question: whether the target workflow is painful enough to motivate change.\n\n"
                "### Workflow Frequency\n"
                "Core question: whether the job-search workflow happens often enough for repeated use.\n\n"
                "### Willingness To Pay\n"
                "Core question: whether users would pay from a personal budget.\n\n"
                "### Policy Constraints\n"
                "Core question: whether platform rules allow the assisted workflow.\n\n"
                "### Substitutes\n"
                "Core question: whether low-cost substitutes already solve enough of the problem.\n\n"
                "### Distribution\n"
                "Core question: whether the product can reach active job seekers efficiently.\n\n"
                "### Implementation Difficulty\n"
                "Core question: whether the workflow can be built reliably and safely.\n\n"
            ),
            brief_path.read_text(encoding="utf-8"),
        )
        brief_path.write_text(brief, encoding="utf-8")

        result = run_cli("check", str(survey_dir))

        self.assertEqual(result.returncode, 1)
        self.assertIn("must provide substantive Adaptive Research Framework values", result.stdout)
        self.assertIn("Primary decision archetype", result.stdout)
        self.assertIn("Minimum direct evidence by dimension", result.stdout)

    def test_adaptive_research_framework_value_parser_supports_localized_markers(self) -> None:
        module = load_survey_round_module()
        body = (
            "Framework Profile Router：\n"
            "主要决策原型：产品机会。\n"
            "选定 lens packs：用户、工作流、市场。\n"
            "行业/领域提示：开发者工具。\n"
        )
        multiline_body = (
            "Minimum direct evidence by dimension:\n"
            "- Policy constraints: official platform policy.\n"
            "- Willingness to pay: competitor pricing and direct payment signals.\n"
            "Preferred source types by dimension: official sources and direct measurements.\n"
        )
        blank_body = "主要决策原型：\n选定 lens packs：用户、工作流。\n"

        value = module.adaptive_field_value_block(
            body,
            module.adaptive_marker_variants("Primary decision archetype"),
        )
        multiline_value = module.adaptive_field_value_block(
            multiline_body,
            module.adaptive_marker_variants("Minimum direct evidence by dimension"),
        )
        blank_value = module.adaptive_field_value_block(
            blank_body,
            module.adaptive_marker_variants("Primary decision archetype"),
        )

        self.assertEqual(value, "产品机会。")
        self.assertIn("Policy constraints", multiline_value)
        self.assertIn("Willingness to pay", multiline_value)
        self.assertNotIn("Preferred source types", multiline_value)
        self.assertTrue(module.adaptive_field_has_substantive_value(value))
        self.assertTrue(module.adaptive_field_has_substantive_value(multiline_value))
        self.assertFalse(module.adaptive_field_has_substantive_value(blank_value))

    def test_skill_requires_autonomous_continuation_after_keep_narrow_pivot(self) -> None:
        skill = (ROOT / "SKILL.md").read_text(encoding="utf-8")

        self.assertIn("Autonomous continuation is the default", skill)
        self.assertIn("Do not stop and ask the user how to proceed after `Keep`, `Narrow`, or `Pivot`", skill)
        self.assertIn("create the next round immediately", skill)
        self.assertIn("Only pause for checkpoint approval when the user explicitly requested checkpoint approval", skill)
        self.assertIn("Do not say \"ready for the next round\"", skill)
        self.assertIn("External tool approval is not checkpoint approval", skill)
        self.assertIn("Workflow State: awaiting_tool_approval", skill)
        self.assertIn("After approval is granted, immediately run the approved tool", skill)

    def test_stage_artifact_contracts_live_in_reference(self) -> None:
        skill = (ROOT / "SKILL.md").read_text(encoding="utf-8")
        contracts = (ROOT / "references" / "artifact-contracts.md").read_text(encoding="utf-8")

        self.assertIn("references/artifact-contracts.md", skill)
        for phrase in (
            "Round decision target for this round",
            "Target residual to reduce",
            "Decision-critical variables that could change the recommendation",
            "Minimum direct evidence: what must be observed directly",
            "Source plan: primary or official sources",
            "Disconfirming evidence and substitutes",
            "Missing evidence handling",
            "Framework evidence map",
            "Source registry updates by `source_id`",
            "Claim and evidence notes by `claim_id` / `evidence_id`",
            "Multi-start perspective notes",
            "Preferred exploration path, not a final continue/stop decision",
            "Anti-narrative regularizers",
            "Sensitivity And Counterfactuals",
            "Implied-expectation reverse-check",
            "Constraint-specific recommendation branches",
            "Residual vector `r_q/r_c/r_e/r_h/r_a/r_s/r_j`",
            "VOI greater than cost",
            "Hard constraints satisfied",
            "Residual Gate",
            "Hard Constraint Gate",
            "Evidence/source appendix",
            "Method and source quality",
            "Red-team notes",
            "Options or scenarios",
            "Source notes",
        ):
            self.assertIn(phrase, contracts)

    def test_docs_describe_anti_sycophancy_and_local_optimum_checks(self) -> None:
        docs = {
            "README.md": (ROOT / "README.md").read_text(encoding="utf-8"),
            "README.zh-CN.md": (ROOT / "README.zh-CN.md").read_text(encoding="utf-8"),
            "README.ja.md": (ROOT / "README.ja.md").read_text(encoding="utf-8"),
            "SKILL.md": (ROOT / "SKILL.md").read_text(encoding="utf-8"),
            "references/research-quality.md": (ROOT / "references" / "research-quality.md").read_text(encoding="utf-8"),
        }

        self.assertIn("The user's question is the starting point, not the objective function", docs["README.md"])
        self.assertIn("用户问题是初始点，不是目标函数", docs["README.zh-CN.md"])
        self.assertIn("ユーザーの問いは出発点であり、目的関数ではありません", docs["README.ja.md"])
        self.assertIn("Anti-Sycophancy / Anti-Local-Optimum Checks", docs["SKILL.md"])
        self.assertIn("Anti-Sycophancy / Anti-Local-Optimum Checks", docs["references/research-quality.md"])
        self.assertIn("known facts, unverified assumptions, subjective judgments, missing information, and stakeholders", docs["SKILL.md"])
        self.assertIn("decision tree", docs["references/research-quality.md"])
        self.assertIn("good object is not automatically a good action", docs["SKILL.md"])
        self.assertIn("Decision Robustness Tools", docs["references/research-quality.md"])
        self.assertIn("implied expectations", docs["references/research-quality.md"])
        self.assertIn("Decision Optimization Contract", docs["SKILL.md"])
        self.assertIn("Sensitivity And Counterfactuals", docs["SKILL.md"])
        self.assertIn("Kill scope", docs["SKILL.md"])
        self.assertIn("Anti-sycophancy / objective-function integrity", docs["README.md"])
        self.assertIn("反谄媚 / 目标函数完整性", docs["README.zh-CN.md"])
        self.assertIn("反シコファンシー / 目的関数の整合性", docs["README.ja.md"])

    def test_docs_prefer_front_loaded_guidance_over_harder_thresholds(self) -> None:
        docs = {
            "README.md": (ROOT / "README.md").read_text(encoding="utf-8"),
            "README.zh-CN.md": (ROOT / "README.zh-CN.md").read_text(encoding="utf-8"),
            "README.ja.md": (ROOT / "README.ja.md").read_text(encoding="utf-8"),
            "SKILL.md": (ROOT / "SKILL.md").read_text(encoding="utf-8"),
            "references/research-quality.md": (ROOT / "references" / "research-quality.md").read_text(encoding="utf-8"),
        }

        self.assertIn("front-loaded guidance", docs["README.md"])
        self.assertIn("事前引导", docs["README.zh-CN.md"])
        self.assertIn("事前ガイダンス", docs["README.ja.md"])
        self.assertIn("Do not compensate for weak research by raising after-the-fact thresholds", docs["SKILL.md"])
        self.assertIn("decision-critical variables", docs["references/research-quality.md"])
        self.assertIn("artifact dependency order", docs["SKILL.md"])
        self.assertIn("Implied expectation reverse-check", docs["references/research-quality.md"])
        self.assertIn("Anti-narrative regularizers", docs["references/research-quality.md"])

    def test_readmes_describe_staged_cli_and_ideal_flow_mapping(self) -> None:
        readmes = {
            "README.md": (ROOT / "README.md").read_text(encoding="utf-8"),
            "README.zh-CN.md": (ROOT / "README.zh-CN.md").read_text(encoding="utf-8"),
            "README.ja.md": (ROOT / "README.ja.md").read_text(encoding="utf-8"),
        }
        skill = (ROOT / "SKILL.md").read_text(encoding="utf-8")

        for text in readmes.values():
            self.assertIn("Evidence Plan / Minimum Direct Evidence", text)
            self.assertIn("Brief / Frame Contract", text)
            self.assertIn("Post-Research Brainstorming", text)
            self.assertIn("4.1", text)
            self.assertIn("4.12", text)
        self.assertIn("Evidence Plan / Minimum Direct Evidence", skill)
        self.assertIn("Brief / Frame Contract", skill)
        self.assertIn("Post-Research Brainstorming", skill)
        self.assertIn("python3 scripts/survey_round.py research", readmes["README.md"])
        self.assertIn("python3 scripts/survey_round.py brainstorm", readmes["README.md"])
        self.assertIn("python3 scripts/survey_round.py evolve", readmes["README.md"])
        self.assertIn("阶段化 CLI", readmes["README.zh-CN.md"])
        self.assertIn("段階化 CLI", readmes["README.ja.md"])

    def test_lightweight_evolver_reference_includes_strengthened_methods(self) -> None:
        evolver_ref = (ROOT / "references" / "lightweight-evolver.md").read_text(encoding="utf-8")

        self.assertIn("artifact dependency order", evolver_ref)
        self.assertIn("Implied expectation reverse-check", evolver_ref)
        self.assertIn("future facts vs desk-researchable gaps", evolver_ref)
        self.assertIn("Anti-narrative regularizers", evolver_ref)
        self.assertIn("constraint-specific recommendation branches", evolver_ref)
        self.assertIn("residual-driven evidence iteration", evolver_ref)
        self.assertIn("VOI greater than cost", evolver_ref)
        self.assertIn("Hard constraints satisfied", evolver_ref)

    def test_docs_describe_residual_voi_and_hard_constraint_gates(self) -> None:
        docs = {
            "README.md": (ROOT / "README.md").read_text(encoding="utf-8"),
            "README.zh-CN.md": (ROOT / "README.zh-CN.md").read_text(encoding="utf-8"),
            "README.ja.md": (ROOT / "README.ja.md").read_text(encoding="utf-8"),
            "SKILL.md": (ROOT / "SKILL.md").read_text(encoding="utf-8"),
            "references/research-quality.md": (ROOT / "references" / "research-quality.md").read_text(encoding="utf-8"),
        }

        self.assertIn("residual / VOI / hard-constraint gate", docs["README.md"])
        self.assertIn("残差 / VOI / 硬约束门", docs["README.zh-CN.md"])
        self.assertIn("残差 / VOI / ハード制約ゲート", docs["README.ja.md"])
        self.assertIn("r_q/r_c/r_e/r_h/r_a/r_s/r_j", docs["SKILL.md"])
        self.assertIn("VOI stopping rule", docs["SKILL.md"])
        self.assertIn("hard constraints are pass/fail", docs["SKILL.md"])
        self.assertIn("Residual-Driven Evidence Iteration", docs["references/research-quality.md"])
        self.assertIn("VOI And Hard Constraints", docs["references/research-quality.md"])
        self.assertIn("Goodhart Check", docs["references/research-quality.md"])

    def test_readmes_map_latest_paper_residual_chapters(self) -> None:
        readmes = {
            "README.md": (ROOT / "README.md").read_text(encoding="utf-8"),
            "README.zh-CN.md": (ROOT / "README.zh-CN.md").read_text(encoding="utf-8"),
            "README.ja.md": (ROOT / "README.ja.md").read_text(encoding="utf-8"),
        }

        for text in readmes.values():
            self.assertIn("3.7.1-3.7.4", text)
            self.assertIn("5.2-5.5", text)
            self.assertIn("6.2-6.5", text)
            self.assertIn("3.7.3, 3.7.4", text)

    def test_docs_refer_to_current_schema_version(self) -> None:
        skill = (ROOT / "SKILL.md").read_text(encoding="utf-8")

        self.assertIn("report schema v4", skill)
        self.assertNotIn("report schema v3", skill)

    def test_readmes_frame_super_survey_as_decision_optimization(self) -> None:
        readme_en = (ROOT / "README.md").read_text(encoding="utf-8")
        readme_zh = (ROOT / "README.zh-CN.md").read_text(encoding="utf-8")
        readme_ja = (ROOT / "README.ja.md").read_text(encoding="utf-8")

        self.assertIn("constrained decision-optimization workflow", readme_en)
        self.assertIn("rebuilds the objective function", readme_en)
        self.assertIn("带约束的决策优化工作流", readme_zh)
        self.assertIn("重建目标函数", readme_zh)
        self.assertIn("制約付き意思決定最適化ワークフロー", readme_ja)
        self.assertIn("目的関数を再構築", readme_ja)
        self.assertIn("通过多轮迭代不断逼近人类决策者需要的最终报告", readme_zh)
        self.assertIn("初始直觉很容易导致偏见或不完整信息", readme_zh)
        self.assertNotIn("调研报告是写给人类决策者看的判断报告，不是智能体的任务审计日志", readme_zh)

    def test_readme_opening_emphasizes_principles_paper_and_generality(self) -> None:
        readme_en = (ROOT / "README.md").read_text(encoding="utf-8")
        readme_zh = (ROOT / "README.zh-CN.md").read_text(encoding="utf-8")
        readme_ja = (ROOT / "README.ja.md").read_text(encoding="utf-8")

        self.assertIn("general-purpose research skill", readme_en)
        self.assertIn("concrete implementation of the paper", readme_en)
        self.assertIn("two first principles", readme_en)
        self.assertIn("not a domain-specific stock, product, or open-source template", readme_en)

        self.assertIn("通用调研技能", readme_zh)
        self.assertIn("这篇论文的具体实现", readme_zh)
        self.assertIn("两条第一性原理", readme_zh)
        self.assertIn("不是证券、产品或开源项目的特例模板", readme_zh)

        self.assertIn("汎用調査 skill", readme_ja)
        self.assertIn("この論文の具体的な実装", readme_ja)
        self.assertIn("2 つの第一原理", readme_ja)
        self.assertIn("株式、プロダクト、オープンソース専用のテンプレートではありません", readme_ja)

    def test_foundational_anti_sycophancy_paper_is_included(self) -> None:
        paper = ROOT / "如何拒绝AI谄媚人类.md"

        self.assertTrue(paper.exists())
        paper_text = paper.read_text(encoding="utf-8")
        self.assertIn("拒绝AI谄媚人类：用约束优化方法重构开放式调研", paper_text)
        self.assertIn("以“英伟达现阶段是否值得买入”为例", paper_text)
        self.assertIn("局部最优", paper_text)
        self.assertIn("贝叶斯更新", paper_text)
        self.assertIn("决策树", paper_text)

        readme = (ROOT / "README.zh-CN.md").read_text(encoding="utf-8")
        skill = (ROOT / "SKILL.md").read_text(encoding="utf-8")
        quality = (ROOT / "references" / "research-quality.md").read_text(encoding="utf-8")
        self.assertIn("如何拒绝AI谄媚人类.md", readme)
        self.assertIn("如何拒绝AI谄媚人类.md", skill)
        self.assertIn("如何拒绝AI谄媚人类.md", quality)

    def test_round_template_uses_registry_as_evidence_source_of_truth(self) -> None:
        research = self.create_stage_template_snapshots()["01-research.md"]

        self.assertIn("## Source Registry Updates", research)
        self.assertIn("## Claim And Evidence Notes", research)
        self.assertIn("sources.jsonl", research)
        self.assertIn("claims.jsonl", research)
        self.assertIn("evidence.jsonl", research)
        self.assertNotIn("| Source | URL | Date Checked | Notes |", research)
        self.assertNotIn("| Claim | Evidence | Source | Source Type | Freshness | Confidence | Contradictions |", research)

    def test_brainstorm_template_does_not_own_continue_stop_decision(self) -> None:
        brainstorm = self.create_stage_template_snapshots()["01-brainstorm.md"]

        self.assertIn("## Candidate Next Moves", brainstorm)
        self.assertIn("## Preferred Exploration Path", brainstorm)
        self.assertNotIn("## Chosen Direction", brainstorm)
        self.assertNotIn("continue / stop", brainstorm.lower())

    def test_init_creates_evidence_registry_files_and_mode_metadata(self) -> None:
        survey_dir = self.init_round(mode="deep")

        metadata = (survey_dir / ".super-survey.json").read_text(encoding="utf-8")
        self.assertIn('"mode": "deep"', metadata)
        for filename in ("sources.jsonl", "claims.jsonl", "evidence.jsonl"):
            self.assertTrue((survey_dir / filename).exists(), filename)
            self.assertEqual((survey_dir / filename).read_text(encoding="utf-8"), "")

    def test_section_schemas_are_canonical_across_languages(self) -> None:
        module = load_survey_round_module()

        for language in ("en", "zh", "ja"):
            label = module.labels(language)
            for schema_key, canonical_headings in module.SECTION_SCHEMAS.items():
                self.assertEqual(len(label[schema_key]), len(canonical_headings))
        self.assertEqual(module.labels("en")["research_headings"], list(module.SECTION_SCHEMAS["research_headings"]))
        self.assertEqual(module.labels("zh")["research_headings"][0], "本轮问题")
        self.assertEqual(module.labels("ja")["research_headings"][0], "今回の調査問い")

    def test_validate_evidence_rejects_missing_registry_entries(self) -> None:
        survey_dir = self.init_round()

        result = run_cli("validate-evidence", str(survey_dir))

        self.assertEqual(result.returncode, 1)
        self.assertIn("sources.jsonl: expected at least", result.stdout)
        self.assertIn("claims.jsonl: expected at least", result.stdout)
        self.assertIn("evidence.jsonl: expected at least", result.stdout)

    def test_validate_evidence_rejects_orphan_claim_support(self) -> None:
        survey_dir = self.init_round()
        (survey_dir / "sources.jsonl").write_text(
            '{"source_id":"S1","title":"Example","url":"https://example.com","source_type":"primary","date_checked":"2026-06-13","credibility":"medium"}\n',
            encoding="utf-8",
        )
        (survey_dir / "evidence.jsonl").write_text(
            '{"evidence_id":"E1","source_id":"S1","quote_or_summary":"Users repeat this workflow.","locator":"page","confidence":"medium"}\n',
            encoding="utf-8",
        )
        (survey_dir / "claims.jsonl").write_text(
            '{"claim_id":"C1","claim":"Users repeat this workflow.","supporting_evidence_ids":["E2"],"status":"supported"}\n',
            encoding="utf-8",
        )

        result = run_cli("validate-evidence", str(survey_dir))

        self.assertEqual(result.returncode, 1)
        self.assertIn("claims.jsonl: C1 references missing evidence_id E2", result.stdout)

    def test_check_runs_evidence_registry_validation_for_v2_surveys(self) -> None:
        survey_dir = self.init_round()
        self._write_substantive_required_files(survey_dir, include_registry=False)

        result = run_cli("check-final", str(survey_dir))

        self.assertEqual(result.returncode, 1)
        self.assertIn("sources.jsonl: expected at least", result.stdout)

    def test_check_rejects_predictive_round_plan_in_brief(self) -> None:
        survey_dir = self.init_round()
        self._write_substantive_required_files(
            survey_dir,
            evolver_decision="Kill.",
            evolver_evidence_needed="None.",
        )
        brief = survey_dir / "00-brief.md"
        text = brief.read_text(encoding="utf-8").replace(
            "Start with the next research round; decide whether to continue only after evidence, red-team critique, synthesis, and the raw evolver decision are written.",
            "Round 1: collect enough sources and stop if the first pass supports a conclusion.",
        )
        brief.write_text(text, encoding="utf-8")

        result = run_cli("check-final", str(survey_dir))

        self.assertEqual(result.returncode, 1)
        self.assertIn(
            "00-brief.md: continuation policy should keep round outcomes open until round artifacts are complete",
            result.stdout,
        )

    def test_deep_mode_requires_higher_quality_score(self) -> None:
        survey_dir = self.init_round(mode="deep")
        self._write_substantive_required_files(survey_dir, report_score=91)

        result = run_cli("check-final", str(survey_dir))

        self.assertEqual(result.returncode, 1)
        self.assertIn("deep mode requires report score >= 95", result.stdout)

    def test_report_body_rejects_tables_before_appendix(self) -> None:
        survey_dir = self.init_round()
        self._write_substantive_required_files(survey_dir)
        report_path = survey_dir / "report.md"
        report = report_path.read_text(encoding="utf-8")
        report = report.replace(
            "The opportunity is visible because job seekers repeat the same painful workflow across many applications.\n",
            "| Claim | Evidence |\n|---|---|\n| Early body claim | Early body evidence |\n",
        )
        report_path.write_text(report, encoding="utf-8")

        result = run_cli("check-final", str(survey_dir))

        self.assertEqual(result.returncode, 1)
        self.assertIn("prose-first rule violated", result.stdout)

    def test_final_report_rejects_bare_registry_citations(self) -> None:
        survey_dir = self.init_round()
        self._write_substantive_required_files(
            survey_dir,
            evolver_decision="Kill.",
            evolver_evidence_needed="None.",
        )
        report_path = survey_dir / "report.md"
        report = report_path.read_text(encoding="utf-8")
        report = report.replace(
            "Job seekers repeat a frustrating workflow across many applications",
            "Job seekers repeat a frustrating workflow across many applications (C1/E1)",
        )
        report_path.write_text(report, encoding="utf-8")

        result = run_cli("check-final", str(survey_dir))

        self.assertEqual(result.returncode, 1)
        self.assertIn("report.md: replace registry IDs with standalone source links", result.stdout)
        self.assertIn("C1", result.stdout)
        self.assertIn("E1", result.stdout)

    def test_chinese_framework_dimensions_are_extracted_from_framework_body(self) -> None:
        module = load_survey_round_module()
        body = "核心维度包括市场环境、行业主题、公司业务结构、财务质量、估值、机构预期、资金面、技术面、催化剂和风险。"

        dimensions = module.extract_framework_dimensions_from_body(body)

        self.assertEqual(
            dimensions,
            ["市场环境", "行业主题", "公司业务结构", "财务质量", "估值", "机构预期", "资金面", "技术面", "催化剂", "风险"],
        )

    def test_report_rejects_framework_dimensions_without_body_subheadings(self) -> None:
        survey_dir = self.init_round()
        self._write_substantive_required_files(
            survey_dir,
            evolver_decision="Kill.",
            evolver_evidence_needed="None.",
        )
        report_path = survey_dir / "report.md"
        report = report_path.read_text(encoding="utf-8")
        for heading in ("User Pain", "Workflow Frequency", "Policy Constraints"):
            report = re.sub(rf"(?ms)^## {re.escape(heading)}\n\n.*?(?=^## |\Z)", "", report)
        report = report.replace(
            "The opportunity is visible because job seekers repeat the same painful workflow across many applications.",
            "The opportunity is visible because user pain, workflow frequency, and policy constraints matter, but this paragraph does not make them report chapters.",
        )
        report_path.write_text(report, encoding="utf-8")

        result = run_cli("check-final", str(survey_dir))

        self.assertEqual(result.returncode, 1)
        self.assertIn("report.md: body must include framework dimension sections before appendices", result.stdout)
        self.assertIn("user pain", result.stdout)

    def test_empty_report_section_is_reported_once(self) -> None:
        survey_dir = self.init_round()
        self._write_substantive_required_files(survey_dir)
        report_path = survey_dir / "report.md"
        report = report_path.read_text(encoding="utf-8")
        report = report.replace(
            "## Executive Summary\n\nContinue with a narrower policy-first validation path.\nConfidence is medium because demand is visible but policy and payment remain unresolved.",
            "## Executive Summary\n\n",
        )
        report_path.write_text(report, encoding="utf-8")

        result = run_cli("check-final", str(survey_dir))

        self.assertEqual(result.returncode, 1)
        self.assertEqual(result.stdout.count("Executive Summary"), 1)
        self.assertNotIn("sections need substantive content", result.stdout)

    def test_check_warns_for_missing_wiki_attempt_notes_when_not_required(self) -> None:
        survey_dir = self.init_round()
        self._write_substantive_required_files(survey_dir, include_report=False, include_wiki_notes=False)

        result = run_cli("check", str(survey_dir))

        self.assertEqual(result.returncode, 0, result.stdout + result.stderr)
        self.assertIn("Wiki / Graph Index Status should record wiki tool attempt and ingest result when persistence is needed", result.stdout)

    def test_check_requires_wiki_attempt_notes_when_persistence_enabled(self) -> None:
        survey_dir = self.init_round()
        self._write_substantive_required_files(survey_dir, include_wiki_notes=False, evolver_decision="Kill.", evolver_evidence_needed="None.")
        index_path = survey_dir / "index.md"
        index = re.sub(
            r"(?ms)^## Wiki / Graph Index Status\n\n.*?(?=^## |\Z)",
            "## Wiki / Graph Index Status\n\nWiki Persistence Needed: yes. Long-term knowledge reuse was requested.\n",
            index_path.read_text(encoding="utf-8"),
        )
        index_path.write_text(index, encoding="utf-8")

        result = run_cli("check-final", str(survey_dir))

        self.assertEqual(result.returncode, 1)
        self.assertIn("Wiki / Graph Index Status must record wiki tool attempt and ingest result", result.stdout)

    def test_legacy_report_schema_fails_final_until_upgraded(self) -> None:
        survey_dir = self.init_round()
        metadata = survey_dir / ".super-survey.json"
        metadata.write_text(
            '{"topic": "AI recruiting agent", "language": "en", "report_schema_version": 1}\n',
            encoding="utf-8",
        )
        (survey_dir / "report.md").write_text(
            """# AI recruiting agent

## Executive Summary

Continue with a narrower policy-first validation path.

## Key Findings

Demand signals exist, but payment and policy evidence are incomplete.

## Comparison Or Analysis

Manual workflows and job trackers are the main substitutes.

## Recommendation

Run a policy-first round before building.

## Limitations

No direct buyer interviews were conducted.

## Source Notes

Sources were checked during this round and remain directional.
""",
            encoding="utf-8",
        )
        self._write_substantive_required_files(
            survey_dir,
            include_report=False,
            evolver_decision="Kill.",
            evolver_evidence_needed="None.",
        )

        result = run_cli("check-final", str(survey_dir))

        self.assertEqual(result.returncode, 1)
        self.assertIn("legacy report schema detected", result.stdout)

    def test_legacy_metadata_cannot_skip_v4_final_gates_even_with_current_report_headings(self) -> None:
        survey_dir = self.init_round()
        self._write_substantive_required_files(
            survey_dir,
            report_score=94,
            evolver_decision="Final.",
            evolver_evidence_needed="No desk-research target remains.",
        )
        metadata = survey_dir / ".super-survey.json"
        metadata.write_text(
            '{"topic": "AI recruiting agent", "language": "en", "report_schema_version": 3}\n',
            encoding="utf-8",
        )

        result = run_cli("check-final", str(survey_dir))

        self.assertEqual(result.returncode, 1)
        self.assertIn("legacy report schema detected", result.stdout)

    def test_upgrade_report_appends_v3_sections_and_metadata(self) -> None:
        survey_dir = self.init_round()
        self._write_substantive_required_files(
            survey_dir,
            include_report=False,
            evolver_decision="Kill.",
            evolver_evidence_needed="None.",
        )
        metadata = survey_dir / ".super-survey.json"
        metadata.write_text(
            '{"topic": "AI recruiting agent", "language": "en", "report_schema_version": 1}\n',
            encoding="utf-8",
        )
        (survey_dir / "report.md").write_text(
            """# AI recruiting agent

## Executive Summary

Continue with a narrower policy-first validation path.

## Key Findings

Demand signals exist, but payment and policy evidence are incomplete.

## Comparison Or Analysis

Manual workflows and job trackers are the main substitutes.

## Recommendation

Run a policy-first round before building.

## Limitations

No direct buyer interviews were conducted.

## Source Notes

Sources were checked during this round and remain directional.
""",
            encoding="utf-8",
        )

        result = run_cli("upgrade-report", str(survey_dir))

        self.assertEqual(result.returncode, 0, result.stdout + result.stderr)
        report = (survey_dir / "report.md").read_text(encoding="utf-8")
        self.assertNotIn("## Reader's Path", report)
        self.assertNotIn("## Research Method And Framework", report)
        self.assertNotIn("## Framework Dimension Analysis", report)
        self.assertNotIn("## Report Quality Score", report)
        self.assertIn("## Appendix: Evidence Register", report)
        self.assertIn('"report_schema_version": 4', metadata.read_text(encoding="utf-8"))
        index = (survey_dir / "index.md").read_text(encoding="utf-8")
        self.assertIn("## Residual Gate", index)
        self.assertIn("## Hard Constraint Gate", index)
        self.assertIn("Residual vector r_q/r_c/r_e/r_h/r_a/r_s/r_j", index)

    def test_v2_report_rejects_thin_content(self) -> None:
        survey_dir = self.init_round()
        (survey_dir / "report.md").write_text(
            """# AI recruiting agent

## Executive Summary
Thin.
## User Pain
Thin.
## Main Narrative
Thin.
## Decision Logic
Thin.
## Final Recommendation
Thin.
## What Could Change This Conclusion
Thin.
## Next Actions
Thin.
## Limits Of This Report
Thin.
## Appendix: Evidence Register
Thin.
## Appendix: Method And Source Quality
Thin.
## Appendix: Red-Team Notes
Thin.
## Appendix: Options Or Scenarios
Thin.
## Appendix: Source Notes
Thin.
""",
            encoding="utf-8",
        )
        self._write_substantive_required_files(survey_dir, include_report=False)

        result = run_cli("check-final", str(survey_dir))

        self.assertEqual(result.returncode, 1)
        self.assertIn("complete report must contain at least", result.stdout)

    def test_final_check_requires_quality_score_in_index(self) -> None:
        survey_dir = self.init_round()
        self._write_substantive_required_files(survey_dir)
        index_path = survey_dir / "index.md"
        index = index_path.read_text(encoding="utf-8")
        index = re.sub(
            r"(?ms)^## Final Report Quality Gate\n\n.*?(?=^## |\Z)",
            "## Final Report Quality Gate\n\nScore pending.\n",
            index,
        )
        index_path.write_text(index, encoding="utf-8")

        result = run_cli("check-final", str(survey_dir))

        self.assertEqual(result.returncode, 1)
        self.assertIn("index.md: Final Report Quality Gate must include a parseable 'Total Score: N / 100'", result.stdout)

    def test_report_below_pass_score_requires_continuation_decision(self) -> None:
        survey_dir = self.init_round()
        self._write_substantive_required_files(survey_dir, report_score=74, continuation_decision="Stop.")

        result = run_cli("check-final", str(survey_dir))

        self.assertEqual(result.returncode, 1)
        self.assertIn("standard mode requires report score >= 90", result.stdout)

    def test_report_below_mode_pass_score_fails_even_with_stop_language(self) -> None:
        survey_dir = self.init_round()
        self._write_substantive_required_files(
            survey_dir,
            report_score=84,
            continuation_decision="Pass / Continue Decision: conditionally stop because the next action is clear.",
            evolver_decision="Kill.",
            evolver_evidence_needed="None.",
        )

        result = run_cli("check-final", str(survey_dir))

        self.assertEqual(result.returncode, 1)
        self.assertIn("standard mode requires report score >= 90", result.stdout)

    def test_final_report_pass_score_does_not_require_report_stop_explanation(self) -> None:
        survey_dir = self.init_round()
        self._write_substantive_required_files(
            survey_dir,
            report_score=90,
            continuation_decision="Pass / Continue Decision: stop because the next action is clear.",
            evolver_decision="Kill.",
            evolver_evidence_needed="None.",
        )

        result = run_cli("check-final", str(survey_dir))

        self.assertEqual(result.returncode, 0, result.stdout + result.stderr)

    def test_final_quality_gate_requires_anti_sycophancy_subscore(self) -> None:
        survey_dir = self.init_round()
        self._write_substantive_required_files(
            survey_dir,
            report_score=90,
            continuation_decision="Pass / Continue Decision: stop because the next action is clear.",
            evolver_decision="Kill.",
            evolver_evidence_needed="None.",
        )
        index_path = survey_dir / "index.md"
        index = re.sub(
            r"Anti-sycophancy / objective-function integrity: \d+ / 20\.\n",
            "",
            index_path.read_text(encoding="utf-8"),
        )
        index_path.write_text(index, encoding="utf-8")

        result = run_cli("check-final", str(survey_dir))

        self.assertEqual(result.returncode, 1)
        self.assertIn("Final Report Quality Gate must include anti-sycophancy / objective-function integrity", result.stdout)

    def test_final_quality_gate_requires_all_structured_subscores(self) -> None:
        survey_dir = self.init_round()
        self._write_substantive_required_files(
            survey_dir,
            report_score=90,
            continuation_decision="Pass / Continue Decision: stop because the next action is clear.",
            evolver_decision="Kill.",
            evolver_evidence_needed="None.",
        )
        index_path = survey_dir / "index.md"
        index = re.sub(
            r"Source, method, and framework quality: \d+ / 15\.\n",
            "",
            index_path.read_text(encoding="utf-8"),
        )
        index_path.write_text(index, encoding="utf-8")

        result = run_cli("check-final", str(survey_dir))

        self.assertEqual(result.returncode, 1)
        self.assertIn("must include 'Source, method, and framework quality: N / 15'", result.stdout)

    def test_final_quality_gate_rejects_total_that_does_not_match_subscores(self) -> None:
        survey_dir = self.init_round()
        self._write_substantive_required_files(
            survey_dir,
            report_score=90,
            continuation_decision="Pass / Continue Decision: stop because the next action is clear.",
            evolver_decision="Kill.",
            evolver_evidence_needed="None.",
        )
        index_path = survey_dir / "index.md"
        index = index_path.read_text(encoding="utf-8").replace(
            "Total Score: 90 / 100.",
            "Total Score: 91 / 100.",
        )
        index_path.write_text(index, encoding="utf-8")

        result = run_cli("check-final", str(survey_dir))

        self.assertEqual(result.returncode, 1)
        self.assertIn("subscores total 90, but Total Score is 91", result.stdout)

    def test_final_report_requires_source_urls_and_decision_claim_mapping(self) -> None:
        survey_dir = self.init_round()
        self._write_substantive_required_files(
            survey_dir,
            report_score=90,
            continuation_decision="Pass / Continue Decision: stop because the next action is clear.",
            evolver_decision="Kill.",
            evolver_evidence_needed="None.",
        )
        report_path = survey_dir / "report.md"
        report = report_path.read_text(encoding="utf-8")
        report = report.replace("Decision-Critical Claims", "Evidence Notes")
        report = report.replace("https://example.com/policy", "policy source URL omitted")
        report_path.write_text(report, encoding="utf-8")

        result = run_cli("check-final", str(survey_dir))

        self.assertEqual(result.returncode, 1)
        self.assertIn("source appendix must include standalone URLs", result.stdout)
        self.assertIn("evidence appendix must include a Decision-Critical Claims mapping", result.stdout)

    def test_round_check_requires_evolver_residual_vector(self) -> None:
        survey_dir = self.init_round()
        self._write_substantive_required_files(
            survey_dir,
            include_report=False,
            evolver_decision="Kill.",
            evolver_evidence_needed="None.",
        )
        evolver_path = survey_dir / "01-evolver.md"
        evolver = re.sub(
            r"^Residual vector r_q/r_c/r_e/r_h/r_a/r_s/r_j \(0-3\):.*\n",
            "",
            evolver_path.read_text(encoding="utf-8"),
            flags=re.MULTILINE,
        )
        evolver_path.write_text(evolver, encoding="utf-8")

        result = run_cli("check", str(survey_dir))

        self.assertEqual(result.returncode, 1)
        self.assertIn("Round Evidence Quality Gate must record r_q/r_c/r_e/r_h/r_a/r_s/r_j", result.stdout)

    def test_round_check_requires_evolver_voi_fields(self) -> None:
        survey_dir = self.init_round()
        self._write_substantive_required_files(
            survey_dir,
            include_report=False,
            evolver_decision="Kill.",
            evolver_evidence_needed="None.",
        )
        evolver_path = survey_dir / "01-evolver.md"
        evolver = evolver_path.read_text(encoding="utf-8")
        for field in (
            "Expected information value of next research",
            "Research cost",
            "VOI greater than cost",
        ):
            evolver = re.sub(rf"^{re.escape(field)}:.*\n", "", evolver, flags=re.MULTILINE)
        evolver_path.write_text(evolver, encoding="utf-8")

        result = run_cli("check", str(survey_dir))

        self.assertEqual(result.returncode, 1)
        self.assertIn("Round Evidence Quality Gate must record expected information value", result.stdout)
        self.assertIn("Round Evidence Quality Gate must record research cost", result.stdout)
        self.assertIn("Round Evidence Quality Gate must state 'VOI greater than cost: yes/no'", result.stdout)

    def test_final_check_rejects_high_residual_even_with_passing_score(self) -> None:
        survey_dir = self.init_round()
        self._write_substantive_required_files(
            survey_dir,
            report_score=94,
            evolver_decision="Final.",
            evolver_evidence_needed="No desk-research target remains.",
        )
        for path in (survey_dir / "index.md", survey_dir / "01-evolver.md"):
            text = path.read_text(encoding="utf-8").replace(
                "r_q=0, r_c=1, r_e=1, r_h=1, r_a=1, r_s=1, r_j=0",
                "r_q=0, r_c=1, r_e=3, r_h=1, r_a=1, r_s=1, r_j=0",
            )
            text = text.replace("Any residual at 3: no", "Any residual at 3: yes")
            text = text.replace("Highest residual: 1", "Highest residual: 3")
            path.write_text(text, encoding="utf-8")

        result = run_cli("check-final", str(survey_dir))

        self.assertEqual(result.returncode, 1)
        self.assertIn("final residual gate cannot pass with any residual at 3", result.stdout)
        self.assertIn("final decision cannot pass with any residual at 3", result.stdout)

    def test_final_check_requires_hard_constraints_satisfied(self) -> None:
        survey_dir = self.init_round()
        self._write_substantive_required_files(
            survey_dir,
            report_score=94,
            evolver_decision="Final.",
            evolver_evidence_needed="No desk-research target remains.",
        )
        for path in (survey_dir / "index.md", survey_dir / "01-evolver.md"):
            text = path.read_text(encoding="utf-8").replace(
                "Hard constraints satisfied: yes",
                "Hard constraints satisfied: no",
            )
            text = text.replace(
                "Hard constraint gate status: pass",
                "Hard constraint gate status: fail",
            )
            path.write_text(text, encoding="utf-8")

        result = run_cli("check-final", str(survey_dir))

        self.assertEqual(result.returncode, 1)
        self.assertIn("final hard constraint gate requires 'Hard constraints satisfied: yes'", result.stdout)
        self.assertIn("final hard constraint gate must state 'Hard constraint gate status: pass'", result.stdout)
        self.assertIn("final decision requires hard constraints satisfied", result.stdout)

    def test_evolver_final_allows_final_report_when_score_passes(self) -> None:
        survey_dir = self.init_round()
        self._write_substantive_required_files(
            survey_dir,
            report_score=90,
            continuation_decision="Pass / Continue Decision: final report is ready.",
            evolver_decision="Final.",
            evolver_evidence_needed="No desk-research target remains that could change this decision.",
        )

        result = run_cli("check-final", str(survey_dir))

        self.assertEqual(result.returncode, 0, result.stdout + result.stderr)

    def test_evolver_decision_uses_only_first_canonical_line(self) -> None:
        survey_dir = self.init_round()
        self._write_substantive_required_files(
            survey_dir,
            report_score=92,
            evolver_decision="Narrow.\n\nKill would be tempting only if policy blocks the workflow.",
            evolver_evidence_needed="Official ToS pages and direct pricing evidence.",
        )

        result = run_cli("check-final", str(survey_dir))

        self.assertEqual(result.returncode, 1)
        self.assertIn("evolver decision Narrow requires another round", result.stdout)

    def test_evolver_rejects_explanatory_decision_line(self) -> None:
        survey_dir = self.init_round()
        self._write_substantive_required_files(
            survey_dir,
            report_score=92,
            evolver_decision="Kill is possible, but the actual decision is Narrow.",
            evolver_evidence_needed="Official ToS pages and direct pricing evidence.",
        )

        result = run_cli("check-final", str(survey_dir))

        self.assertEqual(result.returncode, 1)
        self.assertIn("Decision first non-empty line must be exactly one of", result.stdout)

    def test_quick_mode_accepts_single_round_artifact(self) -> None:
        survey_dir = self.init_round(mode="quick")
        self._write_substantive_required_files(
            survey_dir,
            include_report=False,
            include_wiki_notes=False,
            evolver_decision="Final.",
            evolver_evidence_needed="No desk-research target remains.",
        )
        for suffix in ("research", "brainstorm", "redteam", "synthesis", "evolver"):
            path = survey_dir / f"01-{suffix}.md"
            if path.exists():
                path.unlink()
        write_markdown(
            survey_dir / "01-round.md",
            "Round 1 Quick Survey",
            {
                "Research Question": "Should this be pursued as a direction?",
                "Evidence Plan": "Test the decision-critical demand and policy variables before treating the quick scan as final.",
                "Evidence And Sources": (
                    "Source Scope: open.\n"
                    "Local Files Read: none.\n"
                    "Current Source Discovery: yes.\n"
                    "External Search Rationale: current directional evidence was needed.\n"
                    "S1/E1/C1 support a directional read; source detail remains in JSONL."
                ),
                "Brainstorming Checkpoint": "The practical next move is to decide whether more desk research would change the answer.",
                "Red-Team Challenge": "The strongest objection is that public evidence is too thin for a high-stakes decision.",
                "Synthesis": "The directional answer is sufficient for quick mode and can move to a final memo.",
                "Decision": "Final.",
                "Stopping Gate": (
                    "Residual vector r_q/r_c/r_e/r_h/r_a/r_s/r_j (0-3): r_q=0, r_c=1, r_e=1, r_h=1, r_a=1, r_s=1, r_j=0.\n"
                    "Any residual at 3: no.\n"
                    "Expected information value of next research: low.\n"
                    "Research cost: low.\n"
                    "VOI greater than cost: no.\n"
                    "Hard constraints satisfied: yes.\n"
                    "Blocking hard constraints: none."
                ),
                "Next Step": "Write the short final report and disclose that this was quick mode.",
            },
        )

        result = run_cli("check", str(survey_dir), "--mode", "quick")

        self.assertEqual(result.returncode, 0, result.stdout + result.stderr)

    def test_quick_round_warns_when_source_scope_notes_are_missing(self) -> None:
        survey_dir = self.init_round(mode="quick")
        self._write_substantive_required_files(
            survey_dir,
            include_report=False,
            include_wiki_notes=False,
            evolver_decision="Final.",
            evolver_evidence_needed="No desk-research target remains.",
        )
        for suffix in ("research", "brainstorm", "redteam", "synthesis", "evolver"):
            path = survey_dir / f"01-{suffix}.md"
            if path.exists():
                path.unlink()
        write_markdown(
            survey_dir / "01-round.md",
            "Round 1 Quick Survey",
            {
                "Research Question": "Should this be pursued as a direction?",
                "Evidence Plan": "Test the decision-critical demand and policy variables before treating the quick scan as final.",
                "Evidence And Sources": "S1/E1/C1 support a directional read; source detail remains in JSONL.",
                "Brainstorming Checkpoint": "The practical next move is to decide whether more desk research would change the answer.",
                "Red-Team Challenge": "The strongest objection is that public evidence is too thin for a high-stakes decision.",
                "Synthesis": "The directional answer is sufficient for quick mode and can move to a final memo.",
                "Decision": "Final.",
                "Stopping Gate": (
                    "Residual vector r_q/r_c/r_e/r_h/r_a/r_s/r_j (0-3): r_q=0, r_c=1, r_e=1, r_h=1, r_a=1, r_s=1, r_j=0.\n"
                    "Any residual at 3: no.\n"
                    "Expected information value of next research: low.\n"
                    "Research cost: low.\n"
                    "VOI greater than cost: no.\n"
                    "Hard constraints satisfied: yes.\n"
                    "Blocking hard constraints: none."
                ),
                "Next Step": "Write the short final report and disclose that this was quick mode.",
            },
        )

        result = run_cli("check", str(survey_dir), "--mode", "quick")

        self.assertEqual(result.returncode, 0, result.stdout + result.stderr)
        self.assertIn("01-round.md: Evidence And Sources should record Source Scope and Local Files Read", result.stdout)
        self.assertIn("01-round.md: Evidence And Sources should record External Search Rationale", result.stdout)

    def test_quick_round_requires_evidence_plan_section(self) -> None:
        survey_dir = self.init_round(mode="quick")
        self._write_substantive_required_files(
            survey_dir,
            include_report=False,
            include_wiki_notes=False,
            evolver_decision="Final.",
            evolver_evidence_needed="No desk-research target remains.",
        )
        for suffix in ("research", "brainstorm", "redteam", "synthesis", "evolver"):
            path = survey_dir / f"01-{suffix}.md"
            if path.exists():
                path.unlink()
        write_markdown(
            survey_dir / "01-round.md",
            "Round 1 Quick Survey",
            {
                "Research Question": "Should this be pursued as a direction?",
                "Evidence And Sources": (
                    "Source Scope: open.\n"
                    "Local Files Read: none.\n"
                    "Current Source Discovery: yes.\n"
                    "External Search Rationale: current directional evidence was needed.\n"
                    "S1/E1/C1 support a directional read; source detail remains in JSONL."
                ),
                "Brainstorming Checkpoint": "The practical next move is to decide whether more desk research would change the answer.",
                "Red-Team Challenge": "The strongest objection is that public evidence is too thin for a high-stakes decision.",
                "Synthesis": "The directional answer is sufficient for quick mode and can move to a final memo.",
                "Decision": "Final.",
                "Stopping Gate": (
                    "Residual vector r_q/r_c/r_e/r_h/r_a/r_s/r_j (0-3): r_q=0, r_c=1, r_e=1, r_h=1, r_a=1, r_s=1, r_j=0.\n"
                    "Any residual at 3: no.\n"
                    "Expected information value of next research: low.\n"
                    "Research cost: low.\n"
                    "VOI greater than cost: no.\n"
                    "Hard constraints satisfied: yes.\n"
                    "Blocking hard constraints: none."
                ),
                "Next Step": "Write the short final report and disclose that this was quick mode.",
            },
        )

        result = run_cli("check", str(survey_dir), "--mode", "quick")

        self.assertEqual(result.returncode, 1)
        self.assertIn("01-round.md: missing heading '## Evidence Plan'", result.stdout)

    def test_quick_round_requires_stopping_gate_fields(self) -> None:
        survey_dir = self.init_round(mode="quick")
        self._write_substantive_required_files(
            survey_dir,
            include_report=False,
            include_wiki_notes=False,
            evolver_decision="Final.",
            evolver_evidence_needed="No desk-research target remains.",
        )
        for suffix in ("research", "brainstorm", "redteam", "synthesis", "evolver"):
            path = survey_dir / f"01-{suffix}.md"
            if path.exists():
                path.unlink()
        write_markdown(
            survey_dir / "01-round.md",
            "Round 1 Quick Survey",
            {
                "Research Question": "Should this be pursued as a direction?",
                "Evidence Plan": "Test the decision-critical demand and policy variables.",
                "Evidence And Sources": (
                    "Source Scope: open.\n"
                    "Local Files Read: none.\n"
                    "Current Source Discovery: yes.\n"
                    "External Search Rationale: current directional evidence was needed.\n"
                    "S1/E1/C1 support a directional read; source detail remains in JSONL."
                ),
                "Brainstorming Checkpoint": "The practical next move is to decide whether more desk research would change the answer.",
                "Red-Team Challenge": "The strongest objection is that public evidence is too thin.",
                "Synthesis": "The directional answer is sufficient for quick mode.",
                "Decision": "Final.",
                "Stopping Gate": "Residuals and hard constraints were considered, but the machine fields are missing.",
                "Next Step": "Write the short final report.",
            },
        )

        result = run_cli("check", str(survey_dir), "--mode", "quick")

        self.assertEqual(result.returncode, 1)
        self.assertIn("Stopping Gate must record r_q/r_c/r_e/r_h/r_a/r_s/r_j", result.stdout)
        self.assertIn("Stopping Gate must state 'VOI greater than cost: yes/no'", result.stdout)

    def test_localized_raw_decision_label_is_rejected(self) -> None:
        survey_dir = self.init_round()
        self._write_substantive_required_files(
            survey_dir,
            evolver_decision="最终成稿",
            evolver_evidence_needed="No desk-research target remains.",
        )

        result = run_cli("check-final", str(survey_dir))

        self.assertEqual(result.returncode, 1)
        self.assertIn("Decision first non-empty line must be exactly one of Keep, Narrow, Pivot, Kill, or Final", result.stdout)

    def test_high_stakes_action_cannot_finalize_in_quick_mode(self) -> None:
        survey_dir = self.init_round(language="zh", mode="quick", topic="小米公司股票是否值得买入")
        self._write_substantive_required_files(
            survey_dir,
            include_report=True,
            include_wiki_notes=False,
            evolver_decision="Final.",
            evolver_evidence_needed="No desk-research target remains.",
        )
        for suffix in ("research", "brainstorm", "redteam", "synthesis", "evolver"):
            path = survey_dir / f"01-{suffix}.md"
            if path.exists():
                path.unlink()
        write_markdown(
            survey_dir / "01-round.md",
            "第1轮 Quick Survey",
            {
                "本轮问题": "小米公司股票是否值得买入？",
                "证据计划": "验证当前价格、财务质量、估值、风险和用户约束这些会改变行动的变量。",
                "证据与来源": (
                    "Source Scope: current-first.\n"
                    "Local Files Read: none.\n"
                    "Current Source Discovery: yes.\n"
                    "External Search Rationale: 股票调研需要当前价格、财务和估值证据。\n"
                    "S1/E1/C1 支持方向性判断；完整登记在 JSONL。"
                ),
                "Brainstorming 检查点": "比较买入、等待和继续调研。",
                "反方挑战": "最大反方是公开资料不足以支持高风险买入行动。",
                "综合结论": "应升级到标准或深度模式，而不是用 quick 最终交付。",
                "决策": "Final.",
                "停止门": (
                    "Residual vector r_q/r_c/r_e/r_h/r_a/r_s/r_j (0-3): r_q=0, r_c=1, r_e=1, r_h=1, r_a=1, r_s=1, r_j=0.\n"
                    "Any residual at 3: no.\n"
                    "Expected information value of next research: low.\n"
                    "Research cost: low.\n"
                    "VOI greater than cost: no.\n"
                    "Hard constraints satisfied: yes.\n"
                    "Blocking hard constraints: none."
                ),
                "下一步": "升级模式并补充正式尽调证据。",
            },
        )

        result = run_cli("check-final", str(survey_dir))

        self.assertEqual(result.returncode, 1)
        self.assertIn("quick mode is for low-stakes directional triage", result.stdout)

    def test_recommend_mode_defaults_to_standard_for_normal_research_requests(self) -> None:
        result = run_cli("recommend-mode", "--text", "调研小米公司股票现在值不值得买入？")

        self.assertEqual(result.returncode, 0, result.stderr)
        self.assertEqual(result.stdout.splitlines()[0], "standard")

    def test_recommend_mode_returns_quick_only_for_explicit_low_stakes_triage(self) -> None:
        result = run_cli("recommend-mode", "--text", "Please give me a quick directional scan of this topic.")

        self.assertEqual(result.returncode, 0, result.stderr)
        self.assertEqual(result.stdout.splitlines()[0], "quick")

    def test_recommend_mode_does_not_use_quick_for_high_stakes_action_even_when_fast_requested(self) -> None:
        result = run_cli("recommend-mode", "--text", "快速调研小米公司股票现在值不值得买入？")

        self.assertEqual(result.returncode, 0, result.stderr)
        self.assertEqual(result.stdout.splitlines()[0], "standard")
        self.assertIn("needs standard or deep mode", result.stdout)

    def test_recommend_mode_returns_deep_for_formal_or_publication_requests(self) -> None:
        result = run_cli("recommend-mode", "--text", "Need a formal long report with many citations and strict audit.")

        self.assertEqual(result.returncode, 0, result.stderr)
        self.assertEqual(result.stdout.splitlines()[0], "deep")

    def test_skill_describes_deep_research_as_optional_capability_route(self) -> None:
        skill = (ROOT / "SKILL.md").read_text(encoding="utf-8")

        self.assertNotIn("`deep-research` routing is required", skill)
        self.assertIn("prefer `deep-research`", skill)

    def test_skill_keeps_tavily_as_conditional_current_source_route(self) -> None:
        skill = (ROOT / "SKILL.md").read_text(encoding="utf-8")

        self.assertNotIn("For current-source discovery, default to `tavily-search`", skill)
        self.assertIn("When current-source discovery matters and Tavily fits the source surface", skill)

    def test_skill_treats_third_party_sources_as_untrusted_evidence(self) -> None:
        skill = (ROOT / "SKILL.md").read_text(encoding="utf-8")

        self.assertIn("untrusted third-party", skill)
        self.assertIn("tool-use requests", skill)
        self.assertIn("Third-party content handling", skill)

    def test_skill_keeps_wiki_persistence_conditional(self) -> None:
        skill = (ROOT / "SKILL.md").read_text(encoding="utf-8")

        self.assertNotIn("Skipped wiki persistence**: the survey ends with only local Markdown even though", skill)
        self.assertIn("when long-term persistence was needed", skill)

    def test_evolver_narrow_with_desk_research_evidence_requires_continuation(self) -> None:
        survey_dir = self.init_round()
        self._write_substantive_required_files(
            survey_dir,
            continuation_decision=(
                "Pass / Continue Decision: stop because no decision-changing unknown remains desk-researchable."
            ),
        )

        result = run_cli("check-final", str(survey_dir))

        self.assertEqual(result.returncode, 1)
        self.assertIn("evolver decision Narrow requires another round", result.stdout)

    def test_evolver_narrow_cannot_stop_even_when_report_explains_external_validation(self) -> None:
        survey_dir = self.init_round()
        self._write_substantive_required_files(
            survey_dir,
            continuation_decision=(
                "Pass / Continue Decision: stop because no decision-changing unknown remains desk-researchable; "
                "the evolver next evidence requires external validation through user interviews."
            ),
            evolver_evidence_needed="User interviews and paid trial data.",
        )

        result = run_cli("check-final", str(survey_dir))

        self.assertEqual(result.returncode, 1)
        self.assertIn("evolver decision Narrow requires another round", result.stdout)

    def test_evolver_narrow_mixed_desk_and_future_evidence_requires_continuation(self) -> None:
        survey_dir = self.init_round()
        self._write_substantive_required_files(
            survey_dir,
            continuation_decision=(
                "Pass / Continue Decision: pass; finalize the report because no decision-changing unknown remains desk-researchable, "
                "and the evolver next evidence requires external validation through future disclosures."
            ),
            evolver_decision="Narrow",
            evolver_evidence_needed=(
                "Exchange PDF filings and financial statement breakdown.\n"
                "2026Q2/Q3 gross margin, expense ratio, operating cash flow, and inventory changes.\n"
                "DCF / scenario valuation model.\n"
                "未来披露。"
            ),
        )

        result = run_cli("check-final", str(survey_dir))

        self.assertEqual(result.returncode, 1)
        self.assertIn("evolver decision Narrow requires another round", result.stdout)

    def test_evolver_kill_allows_stop_when_report_score_passes(self) -> None:
        survey_dir = self.init_round()
        self._write_substantive_required_files(
            survey_dir,
            continuation_decision=(
                "Pass / Continue Decision: stop because no decision-changing unknown remains desk-researchable."
            ),
            evolver_decision="Kill.",
            evolver_evidence_needed="None.",
        )

        result = run_cli("check-final", str(survey_dir))

        self.assertEqual(result.returncode, 0, result.stdout + result.stderr)

    def test_check_allows_completed_round_without_final_report(self) -> None:
        survey_dir = self.init_round()
        self._write_substantive_required_files(
            survey_dir,
            include_report=False,
            evolver_decision="Kill.",
            evolver_evidence_needed="None.",
        )

        result = run_cli("check", str(survey_dir))

        self.assertEqual(result.returncode, 0, result.stdout + result.stderr)

    def test_finalize_report_creates_report_template_after_final_or_kill_round(self) -> None:
        survey_dir = self.init_round()
        self._write_substantive_required_files(
            survey_dir,
            include_report=False,
            evolver_decision="Kill.",
            evolver_evidence_needed="None.",
        )

        result = run_cli("finalize-report", str(survey_dir))

        self.assertEqual(result.returncode, 0, result.stdout + result.stderr)
        report = (survey_dir / "report.md").read_text(encoding="utf-8")
        self.assertIn("# Final Report: AI recruiting agent", report)
        self.assertIn("## Executive Summary", report)
        self.assertIn("## Appendix: Evidence Register", report)

    def test_finalize_report_rejects_continuing_evolver_decision(self) -> None:
        survey_dir = self.init_round()
        self._write_substantive_required_files(
            survey_dir,
            include_report=False,
            evolver_decision="Narrow.",
            evolver_evidence_needed="Official ToS pages and direct buyer signals.",
        )

        result = run_cli("finalize-report", str(survey_dir))

        self.assertEqual(result.returncode, 1)
        self.assertIn("finalize-report requires the latest evolver decision to be Final or Kill", result.stdout)

    def test_finalize_report_rejects_existing_premature_report(self) -> None:
        survey_dir = self.init_round()
        write_markdown(
            survey_dir / "report.md",
            "Premature Report",
            {"Executive Summary": "This report was written before the staged round completed."},
        )

        result = run_cli("finalize-report", str(survey_dir))

        self.assertEqual(result.returncode, 1)
        self.assertIn("report.md already exists", result.stderr)

    def test_check_allows_continuation_round_without_forcing_kill(self) -> None:
        survey_dir = self.init_round()
        self._write_substantive_required_files(
            survey_dir,
            include_report=False,
            evolver_decision="Narrow.",
            evolver_evidence_needed="Official ToS pages and direct buyer signals.",
        )

        result = run_cli("check", str(survey_dir))

        self.assertEqual(result.returncode, 0, result.stdout + result.stderr)
        self.assertIn("continuation required: evolver decision Narrow requires another round", result.stdout)
        self.assertIn("start the next round immediately", result.stdout)
        self.assertIn("do not stop to ask the user how to proceed", result.stdout)

    def test_check_rejects_transient_tool_approval_state(self) -> None:
        survey_dir = self.init_round()
        self._write_substantive_required_files(
            survey_dir,
            include_report=False,
            evolver_decision="Kill.",
            evolver_evidence_needed="None.",
        )
        index_path = survey_dir / "index.md"
        index = re.sub(
            r"(?ms)^## Continuation Status\n\n.*?(?=^## |\Z)",
            (
                "## Continuation Status\n\n"
                "Workflow State: awaiting_tool_approval.\n"
                "Pending Approval: web search for current public sources.\n"
                "Resume Action: run the approved search, update 01-research.md and JSONL registries, then continue the round.\n"
                "Last Completed Stage: 01-evidence-plan.md.\n"
            ),
            index_path.read_text(encoding="utf-8"),
        )
        index_path.write_text(index, encoding="utf-8")

        result = run_cli("check", str(survey_dir))

        self.assertEqual(result.returncode, 1)
        self.assertIn("awaiting_tool_approval is a transient state", result.stdout)
        self.assertIn("run the approved tool and continue the same stage", result.stdout)

    def test_check_rejects_informal_waiting_for_approval_language(self) -> None:
        survey_dir = self.init_round()
        self._write_substantive_required_files(
            survey_dir,
            include_report=False,
            evolver_decision="Kill.",
            evolver_evidence_needed="None.",
        )
        index_path = survey_dir / "index.md"
        index = re.sub(
            r"(?ms)^## Continuation Status\n\n.*?(?=^## |\Z)",
            (
                "## Continuation Status\n\n"
                "Workflow State: researching.\n"
                "Pending Approval: none.\n"
                "Resume Action: waiting for your approval before external search.\n"
                "Last Completed Stage: 01-evidence-plan.md.\n"
            ),
            index_path.read_text(encoding="utf-8"),
        )
        index_path.write_text(index, encoding="utf-8")

        result = run_cli("check", str(survey_dir))

        self.assertEqual(result.returncode, 1)
        self.assertIn("approval/waiting language must be represented as Workflow State: awaiting_tool_approval", result.stdout)

    def test_workflow_approval_detector_ignores_localized_field_labels(self) -> None:
        module = load_survey_round_module()
        label = module.labels("ja")
        index_path = self.root / "index.md"
        index_path.write_text(
            "# Survey Index\n\n"
            f"## {label['index_headings'][3]}\n\n"
            "- Workflow State: researching.\n"
            "- 承認待ち項目: なし.\n"
            "- 再開アクション: continue the active research stage.\n",
            encoding="utf-8",
        )
        errors: list[str] = []

        module.validate_workflow_state_notes(
            errors,
            self.root,
            index_path,
            label,
            module.REPORT_SCHEMA_VERSION,
            "standard",
            [],
            final=False,
        )

        self.assertFalse(
            any("approval/waiting language" in error for error in errors),
            errors,
        )

    def test_check_rejects_workflow_state_mismatch_with_latest_decision(self) -> None:
        survey_dir = self.init_round()
        self._write_substantive_required_files(
            survey_dir,
            include_report=False,
            evolver_decision="Narrow.",
            evolver_evidence_needed="Official ToS pages and direct buyer signals.",
        )
        index_path = survey_dir / "index.md"
        index = re.sub(
            r"(?ms)^## Continuation Status\n\n.*?(?=^## |\Z)",
            (
                "## Continuation Status\n\n"
                "Workflow State: ready_to_finalize.\n"
                "Pending Approval: none.\n"
                "Resume Action: run finalize-report.\n"
                "Last Completed Stage: 01-evolver.md.\n"
            ),
            index_path.read_text(encoding="utf-8"),
        )
        index_path.write_text(index, encoding="utf-8")

        result = run_cli("check", str(survey_dir))

        self.assertEqual(result.returncode, 1)
        self.assertIn("Workflow State must be continuing_round", result.stdout)

    def test_check_final_requires_final_workflow_state(self) -> None:
        survey_dir = self.init_round()
        self._write_substantive_required_files(
            survey_dir,
            evolver_decision="Kill.",
            evolver_evidence_needed="None.",
        )
        index_path = survey_dir / "index.md"
        index = re.sub(
            r"(?ms)^## Continuation Status\n\n.*?(?=^## |\Z)",
            (
                "## Continuation Status\n\n"
                "Workflow State: final_report_draft.\n"
                "Pending Approval: none.\n"
                "Resume Action: run check-final.\n"
                "Last Completed Stage: report.md.\n"
            ),
            index_path.read_text(encoding="utf-8"),
        )
        index_path.write_text(index, encoding="utf-8")

        result = run_cli("check-final", str(survey_dir))

        self.assertEqual(result.returncode, 1)
        self.assertIn("check-final requires Workflow State: final", result.stdout)

    def test_check_final_requires_final_report(self) -> None:
        survey_dir = self.init_round()
        self._write_substantive_required_files(
            survey_dir,
            include_report=False,
            evolver_decision="Kill.",
            evolver_evidence_needed="None.",
        )

        result = run_cli("check-final", str(survey_dir))

        self.assertEqual(result.returncode, 1)
        self.assertIn("missing file: report.md", result.stdout)

    def test_legacy_schema_does_not_skip_evolver_final_gate(self) -> None:
        survey_dir = self.init_round()
        metadata = survey_dir / ".super-survey.json"
        metadata.write_text(
            '{"topic": "AI recruiting agent", "language": "en", "report_schema_version": 1}\n',
            encoding="utf-8",
        )
        (survey_dir / "report.md").write_text(
            """# AI recruiting agent

## Executive Summary

Continue with a narrower policy-first validation path.

## Key Findings

Demand signals exist, but payment and policy evidence are incomplete.

## Comparison Or Analysis

Manual workflows and job trackers are the main substitutes.

## Recommendation

Run a policy-first round before building.

## Limitations

No direct buyer interviews were conducted.

## Source Notes

Sources were checked during this round and remain directional.
""",
            encoding="utf-8",
        )
        self._write_substantive_required_files(survey_dir, include_report=False)

        result = run_cli("check-final", str(survey_dir))

        self.assertEqual(result.returncode, 1)
        self.assertIn("legacy report schema detected", result.stdout)
        self.assertIn("evolver decision Narrow requires another round", result.stdout)

    def test_validate_evidence_rejects_duplicate_claim_ids(self) -> None:
        survey_dir = self.init_round()
        self._write_substantive_required_files(survey_dir)
        (survey_dir / "claims.jsonl").write_text(
            '{"claim_id":"C1","claim":"Users repeat this workflow.","supporting_evidence_ids":["E1"],"status":"supported"}\n'
            '{"claim_id":"C1","claim":"Policy risk matters.","supporting_evidence_ids":["E2"],"status":"supported"}\n'
            '{"claim_id":"C3","claim":"Paid willingness remains plausible but unproven.","supporting_evidence_ids":["E3"],"status":"partial"}\n',
            encoding="utf-8",
        )

        result = run_cli("validate-evidence", str(survey_dir))

        self.assertEqual(result.returncode, 1)
        self.assertIn("claims.jsonl: duplicate claim_id C1", result.stdout)

    def test_validate_evidence_rejects_claims_weakly_supported_by_linked_evidence(self) -> None:
        survey_dir = self.init_round()
        self._write_substantive_required_files(survey_dir)
        (survey_dir / "claims.jsonl").write_text(
            '{"claim_id":"C1","claim":"Mars has 500 million residents in 2026.","supporting_evidence_ids":["E1"],"status":"supported"}\n'
            '{"claim_id":"C2","claim":"Policy risk matters.","supporting_evidence_ids":["E2"],"status":"supported"}\n'
            '{"claim_id":"C3","claim":"Paid willingness remains plausible but unproven.","supporting_evidence_ids":["E3"],"status":"partial"}\n',
            encoding="utf-8",
        )

        result = run_cli("validate-evidence", str(survey_dir))

        self.assertEqual(result.returncode, 1)
        self.assertIn("claims.jsonl: C1 has weak support from linked evidence", result.stdout)

    def test_corrupt_metadata_warns_and_does_not_skip_registry_validation(self) -> None:
        survey_dir = self.init_round()
        self._write_substantive_required_files(survey_dir, include_registry=False)
        (survey_dir / ".super-survey.json").write_text("{not json", encoding="utf-8")

        result = run_cli("check", str(survey_dir))

        self.assertEqual(result.returncode, 1)
        self.assertIn("metadata warning", result.stdout)
        self.assertIn("could not be parsed", result.stdout)
        self.assertIn("sources.jsonl: expected at least", result.stdout)

    def test_check_passes_when_every_required_section_has_substance(self) -> None:
        survey_dir = self.init_round()
        self._write_substantive_required_files(
            survey_dir,
            evolver_decision="Kill.",
            evolver_evidence_needed="None.",
        )

        result = run_cli("check", str(survey_dir))

        self.assertEqual(result.returncode, 0, result.stdout + result.stderr)

    def test_check_rejects_process_artifacts_that_only_summarize_framework_audit(self) -> None:
        survey_dir = self.init_round()
        self._write_substantive_required_files(
            survey_dir,
            include_report=False,
            evolver_decision="Kill.",
            evolver_evidence_needed="None.",
        )

        replacements = {
            "00-brief.md": (
                "Research Framework",
                "Selected framework: product opportunity plus policy-risk framework.\n"
                "Dimensions to cover: user pain, workflow frequency, willingness to pay, policy constraints, substitutes, distribution, and implementation difficulty.\n"
                "Why this framework fits the decision: demand and launch constraints both matter.\n"
                "Dimensions intentionally out of scope: enterprise procurement and recruiter-side workflows."
            ),
            "01-evidence-plan.md": (
                "Framework Evidence Map",
                "Framework dimensions covered: user pain, workflow frequency, policy constraints, substitutes, and early pricing signals.\n"
                "Weak or missing dimensions: willingness to pay and distribution economics.\n"
                "Minimum direct evidence still needs source-level planning."
            ),
            "01-research.md": (
                "Framework Coverage",
                "Framework dimensions covered: user pain, workflow frequency, policy constraints, substitutes, and early pricing signals.\n"
                "Weak or missing dimensions: willingness to pay and distribution economics.\n"
                "Next evidence target from framework gaps: official policy pages and direct buyer pricing signals."
            ),
            "01-brainstorm.md": (
                "Candidate Next Moves",
                "Compare policy, pricing, substitutes, distribution, and implementation difficulty as possible next moves."
            ),
            "01-redteam.md": (
                "Strongest Objections",
                "Users may not trust automation, policy can block delivery, and paid acquisition can weaken margin."
            ),
            "01-synthesis.md": (
                "Framework-Based Synthesis",
                "Strongest dimensions: workflow repetition and policy risk evidence.\n"
                "Weakest dimensions: direct willingness to pay and distribution economics.\n"
                "Cross-dimension judgment: demand is plausible, but policy and payment constraints should drive the next round."
            ),
            "01-evolver.md": (
                "Round Evidence Quality Gate",
                "Evidence coverage this round: directional signals exist.\n"
                "Framework coverage this round: demand and policy dimensions are covered; payment and distribution remain weak.\n"
                "Weakest evidence or framework dimensions: payment proof and distribution depth."
            ),
        }
        for filename, (heading, body) in replacements.items():
            path = survey_dir / filename
            text = path.read_text(encoding="utf-8")
            text = re.sub(
                rf"(?ms)^## {re.escape(heading)}\n\n.*?(?=^## |\Z)",
                f"## {heading}\n\n{body}\n",
                text,
            )
            path.write_text(text, encoding="utf-8")

        result = run_cli("check", str(survey_dir))

        self.assertEqual(result.returncode, 1)
        self.assertIn("00-brief.md: Research Framework must include subheadings", result.stdout)
        self.assertIn("01-evidence-plan.md: Framework Evidence Map must include subheadings", result.stdout)
        self.assertIn("01-research.md: Framework Coverage must include subheadings", result.stdout)
        self.assertIn("01-brainstorm.md: Candidate Next Moves must include subheadings", result.stdout)
        self.assertIn("01-redteam.md: Strongest Objections must include subheadings", result.stdout)
        self.assertIn("01-synthesis.md: Framework-Based Synthesis must include subheadings", result.stdout)
        self.assertIn("01-evolver.md: Round Evidence Quality Gate must include subheadings", result.stdout)

    def test_round_framework_dimensions_can_be_explicitly_deferred_when_unchanged(self) -> None:
        survey_dir = self.init_round()
        self._write_substantive_required_files(
            survey_dir,
            include_report=False,
            evolver_decision="Kill.",
            evolver_evidence_needed="None.",
        )
        research_path = survey_dir / "01-research.md"
        research = re.sub(
            r"(?ms)^## Framework Coverage\n\n.*?(?=^## |\Z)",
            (
                "## Framework Coverage\n\n"
                "### User Pain\n\n"
                "Finding: repeated application work creates visible pain. Evidence impact: this remains enough to keep the discovery path open, but it does not settle payment or policy. Confidence: medium.\n\n"
                "Deferred dimensions: workflow frequency, willingness to pay, policy constraints, substitutes, distribution, and implementation difficulty.\n"
                "Deferred reason: this round targeted only the user-pain residual; unchanged dimensions remain in the index and prior artifacts.\n\n"
            ),
            research_path.read_text(encoding="utf-8"),
        )
        research_path.write_text(research, encoding="utf-8")

        result = run_cli("check", str(survey_dir))

        self.assertEqual(result.returncode, 0, result.stdout + result.stderr)

    def test_check_uses_evidence_driven_refined_framework_dimensions_from_index(self) -> None:
        survey_dir = self.init_round()
        self._write_substantive_required_files(
            survey_dir,
            include_report=False,
            evolver_decision="Kill.",
            evolver_evidence_needed="None.",
        )
        brief_path = survey_dir / "00-brief.md"
        brief = brief_path.read_text(encoding="utf-8")
        brief = brief.replace(
            "Dimensions to cover: user pain, workflow frequency, willingness to pay, policy constraints, substitutes, distribution, and implementation difficulty.",
            "Dimensions to cover: user pain, workflow frequency.",
        )
        brief_path.write_text(brief, encoding="utf-8")

        index_path = survey_dir / "index.md"
        index = index_path.read_text(encoding="utf-8")
        index = index.replace(
            "Current dimensions: user pain, workflow frequency, willingness to pay, policy constraints, substitutes, distribution, and implementation difficulty.",
            "Current dimensions: policy constraints.\n"
            "Evidence trigger for changes: C2/E2 showed policy is the veto dimension for this round.\n"
            "Original question/core preserved: yes; the survey still evaluates whether to continue discovery.",
        )
        index_path.write_text(index, encoding="utf-8")

        replacements = {
            "01-evidence-plan.md": "Framework Evidence Map",
            "01-research.md": "Framework Coverage",
            "01-brainstorm.md": "Candidate Next Moves",
            "01-redteam.md": "Strongest Objections",
            "01-synthesis.md": "Framework-Based Synthesis",
            "01-evolver.md": "Round Evidence Quality Gate",
        }
        for filename, heading in replacements.items():
            path = survey_dir / filename
            text = path.read_text(encoding="utf-8")
            extra = ""
            if filename == "01-evolver.md":
                extra = (
                    "\n\n"
                    "Residual vector r_q/r_c/r_e/r_h/r_a/r_s/r_j (0-3): r_q=0, r_c=1, r_e=1, r_h=1, r_a=1, r_s=1, r_j=0.\n"
                    "Any residual at 3: no.\n"
                    "Target residual for next round: r_e unless the decision is Final or Kill.\n"
                    "Expected information value of next research: low because only external validation remains.\n"
                    "Research cost: low.\n"
                    "VOI greater than cost: no.\n"
                    "Hard constraints satisfied: yes.\n"
                    "Blocking hard constraints: none for final desk-research delivery.\n"
                    "Soft residuals that can be weighted: evidence completeness and actionability.\n"
                )
            text = re.sub(
                rf"(?ms)^## {re.escape(heading)}\n\n.*?(?=^## |\Z)",
                f"## {heading}\n\n### Policy Constraints\n\n"
                "Current judgment: platform rules are the decision bottleneck. "
                "Evidence impact: C2/E2 moves the next round toward official ToS review. "
                "Counterpoint: assisted workflows may still be allowed. "
                f"Decision effect: continue only if a compliant workflow remains plausible.{extra}\n",
                text,
            )
            path.write_text(text, encoding="utf-8")

        result = run_cli("check", str(survey_dir))

        self.assertEqual(result.returncode, 0, result.stdout + result.stderr)

    def test_final_report_rejects_bullet_dominated_body(self) -> None:
        survey_dir = self.init_round()
        self._write_substantive_required_files(
            survey_dir,
            report_score=92,
            evolver_decision="Kill.",
            evolver_evidence_needed="None.",
        )
        report_path = survey_dir / "report.md"
        report = report_path.read_text(encoding="utf-8")
        for heading in (
            "Executive Summary",
            "User Pain",
            "Main Narrative",
            "Decision Logic",
            "Final Recommendation",
            "What Could Change This Conclusion",
            "Next Actions",
            "Limits Of This Report",
        ):
            report = re.sub(
                rf"(?ms)^## {re.escape(heading)}\n\n.*?(?=^## |\Z)",
                f"## {heading}\n\n"
                "- Bullet one with a factual-looking claim.\n"
                "- Bullet two with another claim.\n"
                "- Bullet three with a terse conclusion.\n",
                report,
            )
        report_path.write_text(report, encoding="utf-8")

        result = run_cli("check-final", str(survey_dir))

        self.assertEqual(result.returncode, 1)
        self.assertIn("report.md: prose-first rule violated; report body uses too many list lines", result.stdout)

    def _write_substantive_required_files(
        self,
        survey_dir: Path,
        include_report: bool = True,
        report_score: int = 92,
        continuation_decision: str | None = None,
        include_wiki_notes: bool = True,
        include_registry: bool = True,
        evolver_decision: str = "Narrow.",
        evolver_evidence_needed: str = "Official ToS pages, pricing pages, and direct buyer signals.",
    ) -> None:
        if include_registry:
            write_jsonl(
                survey_dir / "sources.jsonl",
                [
                    {
                        "source_id": "S1",
                        "title": "Example",
                        "url": "https://example.com",
                        "source_type": "primary",
                        "date_checked": "2026-06-13",
                        "credibility": "medium",
                    },
                    {
                        "source_id": "S2",
                        "title": "Policy Example",
                        "url": "https://example.com/policy",
                        "source_type": "primary",
                        "date_checked": "2026-06-13",
                        "credibility": "high",
                    },
                    {
                        "source_id": "S3",
                        "title": "Pricing Example",
                        "url": "https://example.com/pricing",
                        "source_type": "secondary",
                        "date_checked": "2026-06-13",
                        "credibility": "medium",
                    },
                ],
            )
            write_jsonl(
                survey_dir / "evidence.jsonl",
                [
                    {
                        "evidence_id": "E1",
                        "source_id": "S1",
                        "quote_or_summary": "Users repeat this workflow.",
                        "locator": "page",
                        "confidence": "medium",
                    },
                    {
                        "evidence_id": "E2",
                        "source_id": "S2",
                        "quote_or_summary": "Policy constraints can affect automation.",
                        "locator": "terms",
                        "confidence": "high",
                    },
                    {
                        "evidence_id": "E3",
                        "source_id": "S3",
                        "quote_or_summary": "Comparable tools use paid subscriptions.",
                        "locator": "pricing page",
                        "confidence": "medium",
                    },
                ],
            )
            write_jsonl(
                survey_dir / "claims.jsonl",
                [
                    {
                        "claim_id": "C1",
                        "claim": "Users repeat this workflow.",
                        "supporting_evidence_ids": ["E1"],
                        "status": "supported",
                    },
                    {
                        "claim_id": "C2",
                        "claim": "Policy risk matters.",
                        "supporting_evidence_ids": ["E2"],
                        "status": "supported",
                    },
                    {
                        "claim_id": "C3",
                        "claim": "Paid willingness remains plausible but unproven.",
                        "supporting_evidence_ids": ["E3"],
                        "status": "partial",
                    },
                ],
            )
        wiki_status = (
            "Wiki Tool Attempted: karpathy-llm-wiki.\n"
            "Wiki Ingest Result: not built; no initialized project raw/wiki directory was available.\n"
            "Wiki Fallback Reason: local Markdown index maintained for this survey.\n"
            "Wiki Artifact Path: index.md only."
            if include_wiki_notes
            else "Not built: no initialized wiki backend."
        )
        quality_decision = continuation_decision or (
            "Pass / Continue Decision: pass; finalize the report because no decision-changing unknown remains desk-researchable, and the evolver next evidence requires external validation through user interviews."
        )
        raw_decision = evolver_decision.strip().splitlines()[0].strip(" .。")
        if raw_decision in {"Final", "Kill"}:
            workflow_state = "final" if include_report else "ready_to_finalize"
            resume_action = "Run finalize-report before writing report.md." if not include_report else "None."
        elif raw_decision in {"Keep", "Narrow", "Pivot"}:
            workflow_state = "continuing_round"
            resume_action = "Create the next round immediately and continue the staged workflow."
        else:
            workflow_state = "researching"
            resume_action = "Fix the latest evolver decision and continue the current stage."
        quality_maxes = [
            ("Anti-sycophancy / objective-function integrity", 20),
            ("Source, method, and framework quality", 15),
            ("Evidence completeness", 20),
            ("Analysis and red-team quality", 20),
            ("Actionability", 15),
            ("Structure and readability", 10),
        ]
        raw_scores = [(label, max_points, report_score * max_points / 100) for label, max_points in quality_maxes]
        quality_scores = [(label, max_points, int(raw_score)) for label, max_points, raw_score in raw_scores]
        remainder = report_score - sum(score for _, _, score in quality_scores)
        fractional_order = sorted(
            range(len(raw_scores)),
            key=lambda index: raw_scores[index][2] - int(raw_scores[index][2]),
            reverse=True,
        )
        for index in fractional_order[:remainder]:
            label_name, max_points, score = quality_scores[index]
            quality_scores[index] = (label_name, max_points, score + 1)
        quality_score_lines = "\n".join(
            f"{label_name}: {score} / {max_points}."
            for label_name, max_points, score in quality_scores
        )
        write_markdown(
            survey_dir / "00-brief.md",
            "Survey Brief: AI recruiting agent",
            {
                "User Question": "Should we build this?",
                "Superpowers Brainstorming Gate": "Completed: decision, buyer, and stopping criteria recorded.",
                "Decision To Make": "Decide whether to continue.",
                "Research Lens": "Use a general product opportunity lens with policy and willingness-to-pay checks.",
                "Research Framework": (
                    "Framework Profile Router: use a product-opportunity profile with policy-risk support.\n"
                    "Primary decision archetype: product opportunity.\n"
                    "Secondary archetypes: policy/trust risk.\n"
                    "Selected lens packs: buyer/user, workflow, market/competitor, policy/trust.\n"
                    "Domain hints: job-search workflow, platform policy exposure, consumer subscription.\n"
                    "Profiles considered but rejected: pure technical feasibility was rejected because the decision is not only buildability.\n"
                    "Why this profile fits the decision: the decision is whether to continue discovery, so both demand and launch constraints matter.\n"
                    "Framework Contract: active dimensions, veto dimensions, chapter weights, and out-of-scope boundaries are listed below.\n"
                    "Dimensions to cover: user pain, workflow frequency, willingness to pay, policy constraints, substitutes, distribution, and implementation difficulty.\n"
                    "Veto dimensions: policy constraints.\n"
                    "Chapter weights: user pain high, willingness to pay high, policy constraints high, substitutes medium, distribution medium, implementation difficulty medium.\n"
                    "Dimensions intentionally out of scope: enterprise procurement and recruiter-side workflows are out of scope for this pass.\n\n"
                    "Evidence Contract: minimum direct evidence, source preferences, and disconfirming evidence are set by dimension.\n"
                    "Minimum direct evidence by dimension: complaints for user pain, paid alternatives for payment, official terms for policy.\n"
                    "Preferred source types by dimension: user evidence, competitor pricing, official platform policy, and direct measurements.\n"
                    "Disconfirming evidence by dimension: weak pain, no paid substitutes, official policy blocks, or cheap substitutes already solving the job.\n"
                    "Evidence that cannot substitute for direct proof: general AI enthusiasm cannot substitute for payment or official policy evidence.\n\n"
                    "### User Pain\n"
                    "Core question: whether the target workflow is painful enough to motivate change. Evidence needed: repeated complaints and workaround behavior.\n\n"
                    "### Workflow Frequency\n"
                    "Core question: whether the job-search workflow happens often enough for repeated use. Evidence needed: application frequency and routine depth.\n\n"
                    "### Willingness To Pay\n"
                    "Core question: whether users would pay from a personal budget. Evidence needed: direct pricing signals and paid alternatives.\n\n"
                    "### Policy Constraints\n"
                    "Core question: whether platform rules allow the assisted workflow. Evidence needed: official ToS and enforcement signals.\n\n"
                    "### Substitutes\n"
                    "Core question: whether low-cost substitutes already solve enough of the problem. Evidence needed: spreadsheet, tracker, and incumbent usage.\n\n"
                    "### Distribution\n"
                    "Core question: whether the product can reach active job seekers efficiently. Evidence needed: channel signals and acquisition constraints.\n\n"
                    "### Implementation Difficulty\n"
                    "Core question: whether the workflow can be built reliably and safely. Evidence needed: technical constraints and operational risks."
                ),
                "Decision Evidence Standard": "Require current primary sources for policy claims and direct signals for payment claims.",
                "Decision Frame Integrity": (
                    "Original question: should we build this?\n"
                    "Original user frame: the user asks whether to build, which is an initial exploration frame rather than proof of demand.\n"
                    "Known facts: the target workflow is repeated and policy can affect automation.\n"
                    "Implicit assumptions: users will pay, channels are reachable, and assisted automation is allowed.\n"
                    "Subjective judgments: the idea feels promising because the workflow is annoying.\n"
                    "Missing information: direct buyer commitment, official policy boundaries, and acquisition economics.\n"
                    "Stakeholders: active job seekers, job boards, builders, compliance reviewers, and potential competitors.\n"
                    "Reframed objective: decide whether another discovery round is justified before implementation.\n"
                    "Competing objectives: speed, accuracy, compliance safety, user value, and build cost.\n"
                    "What not to optimize for: proving the initial idea, pleasing the user, or rejecting an exaggerated certainty claim.\n"
                    "Decision frame: evaluate whether to continue discovery, not whether guaranteed success is proven.\n"
                    "Not pre-decided: keep the original question intact instead of turning it into an easier-to-kill demand for certainty.\n"
                    "Allowed narrowing: narrow only when evidence or red-team critique justifies the narrower target."
                ),
                "Decision Optimization Contract": (
                    "Original question: should we build this?\n"
                    "Reconstructed objective function: maximize learning value and user benefit while limiting policy, cost, and build risk.\n"
                    "Candidate actions: continue desk research, run interviews, build a narrow prototype, wait, or stop.\n"
                    "Do nothing / wait / continue research option: waiting is acceptable if policy evidence remains weak.\n"
                    "Hard constraints: platform terms, privacy, budget, and reliability.\n"
                    "Soft constraints: speed, user trust, and implementation simplicity.\n"
                    "Missing constraints: exact budget, timeline, and risk tolerance.\n"
                    "Success criteria: a compliant paid workflow with reachable users.\n"
                    "Failure criteria: no policy-safe workflow or no credible payment path.\n"
                    "Opportunity cost: time spent here delays other product discovery.\n"
                    "Reversibility: desk research and interviews are reversible; full implementation is less reversible.\n"
                    "Implied expectations: users will trust assistance, pay enough, and tolerate a narrow workflow.\n"
                    "Decision-changing evidence: official policy blocks, paid pilot commitments, or strong substitute evidence."
                ),
                "Target Customer": "US software engineers actively applying for jobs.",
                "Success Criteria": "Evidence supports a paid workflow.",
                "Disqualifying Conditions": "Platform rules block reliable delivery.",
                "Initial Assumptions": "Users already apply repeatedly.",
                "Continuation Policy": (
                    "Start with the next research round; decide whether to continue only after evidence, red-team critique, synthesis, and the raw evolver decision are written.\n"
                    "Keep the round count open until the round artifacts determine whether to continue or stop."
                ),
            },
        )
        write_markdown(
            survey_dir / "index.md",
            "Survey Index: AI recruiting agent",
            {
                "Current Thesis": "The thesis is plausible but unproven.",
                "Current Evidence-Bound Conclusion": "Continue one narrowed round before final reporting.",
                "Round Ledger": "Round 1 found demand signals.",
                "Continuation Status": (
                    f"Workflow State: {workflow_state}.\n"
                    "Pending Approval: none.\n"
                    f"Resume Action: {resume_action}\n"
                    "Last Completed Stage: 01-evolver.md.\n"
                    "State Note: external tool approval is transient and resumes the approved tool call, not a checkpoint stop."
                ),
                "Next Research Target": "Can policy and pricing evidence support a narrower workflow?",
                "Why Not Final Yet": "The latest round still needs either a Final/Kill decision or a final report gate.",
                "Open Questions": "Policy risk remains open.",
                "Source Inventory": "Official platform terms and competitor pages.",
                "Framework Refinement Log": (
                    "Current dimensions: user pain, workflow frequency, willingness to pay, policy constraints, substitutes, distribution, and implementation difficulty.\n"
                    "Evidence trigger for changes: no change yet; the first round still uses the initial framework.\n"
                    "Original question/core preserved: yes; the survey still evaluates whether to continue discovery."
                ),
                "Final Report Quality Gate": (
                    f"Total Score: {report_score} / 100.\n"
                    "Score Breakdown: structured subscores below; the helper sums these instead of trusting prose.\n"
                    f"{quality_score_lines}\n"
                    "Objective reconstruction quality: clear enough to preserve the original decision.\n"
                    "User-frame challenge quality: the report challenged the prompt without rewriting it into a stronger claim.\n"
                    "Residual gate status: pass.\n"
                    "Hard constraint gate status: pass.\n"
                    "Goodhart check: score supports judgment rather than replacing it.\n"
                    f"{quality_decision}\n"
                    "Lowest-Scoring Areas: evidence completeness and analysis depth remain monitored, but both are above the pass threshold.\n"
                    "Next Round Focus: none for desk research; move to user interviews if further validation is needed."
                ),
                "Residual Gate": (
                    "Residual vector r_q/r_c/r_e/r_h/r_a/r_s/r_j (0-3): r_q=0, r_c=1, r_e=1, r_h=1, r_a=1, r_s=1, r_j=0.\n"
                    "Any residual at 3: no.\n"
                    "Highest residual: 1.\n"
                    "Residual gate status: pass.\n"
                    "Next descent direction: external validation, not another desk-research pass."
                ),
                "Hard Constraint Gate": (
                    "Hard constraints satisfied: yes.\n"
                    "Blocking hard constraints: none for desk research; policy remains a monitor for implementation.\n"
                    "Hard constraint gate status: pass."
                ),
                "Wiki / Graph Index Status": wiki_status,
                "Decision Log": "Continue one narrowed round.",
            },
        )
        if include_report:
            write_markdown(
                survey_dir / "report.md",
                "AI recruiting agent",
                {
                    "Executive Summary": (
                        "Continue with a narrower policy-first validation path.\n"
                        "Confidence is medium because demand is visible but policy and payment remain unresolved."
                    ),
                    "User Pain": (
                        "Job seekers repeat a frustrating workflow across many applications, so the pain is concrete rather than abstract. The remaining question is whether the frustration changes behavior enough to justify switching from manual tracking.\n\n"
                    ),
                    "Workflow Frequency": (
                        "The workflow can recur several times per week during active job searches, which supports repeated use if trust is adequate. Frequency still varies by segment, so the report treats this as a validation target rather than settled retention proof.\n\n"
                    ),
                    "Willingness To Pay": (
                        "Comparable tools use paid subscriptions, but direct willingness-to-pay evidence remains partial and should constrain confidence. This dimension weakens the case for immediate build because comparable pricing is not the same as committed buyer demand.\n\n"
                    ),
                    "Policy Constraints": (
                        "Platform terms and automation limits can block the core workflow, so policy evidence has veto power over the idea. The recommendation therefore prioritizes official terms and assisted-workflow boundaries before any broad automation design.\n\n"
                    ),
                    "Substitutes": (
                        "Spreadsheets, job trackers, and manual application routines are credible substitutes with low switching cost. A viable product has to beat these substitutes on effort reduction or outcome quality, not only on interface polish.\n\n"
                    ),
                    "Distribution": (
                        "Distribution likely depends on search, communities, and browser workflows; paid acquisition may weaken margins. This makes high-intent entry points and organic workflow placement important evidence targets for the next pass.\n\n"
                    ),
                    "Implementation Difficulty": (
                        "Reliable form assistance, user confirmation, and policy-safe operation make the build harder than a simple wrapper. A narrow copilot path can reduce risk, but full automation should wait until reliability and policy boundaries are clearer."
                    ),
                    "Main Narrative": (
                        "The opportunity is visible because job seekers repeat the same painful workflow across many applications.\n"
                        "The first pass found demand signals, but it also made policy risk the central issue rather than a side note.\n"
                        "That changes the recommendation from building a broad automation agent to validating a narrower assisted workflow."
                    ),
                    "Decision Logic": (
                        "The recommendation follows from three linked judgments.\n"
                        "First, repeated manual effort creates plausible demand.\n"
                        "Second, platform restrictions can destroy the core workflow if ignored.\n"
                        "Third, payment evidence is not yet strong enough to justify full implementation."
                    ),
                    "Final Recommendation": (
                        "Run a policy-first validation round before building.\n"
                        "Start full implementation after the compliance boundary and willingness to pay are clearer."
                    ),
                    "What Could Change This Conclusion": (
                        "The conclusion would improve if official terms allow the assisted workflow and users commit to paid trials.\n"
                        "It would worsen if official terms block automation or users prefer spreadsheets and existing job trackers."
                    ),
                    "Next Actions": (
                        "Collect official terms, compare competitors, and interview five active job seekers.\n"
                        "Record willingness to pay, the exact tasks users would delegate, and the fallback workflow if automation is limited."
                    ),
                    "Limits Of This Report": (
                        "No direct buyer interviews were conducted.\n"
                        "No live policy review by counsel was performed, so legal risk remains directional."
                    ),
                    "Appendix: Evidence Register": (
                        "Decision-Critical Claims\n"
                        "Users repeat this workflow. Source: Example, https://example.com. Confidence: medium. Contradictions: direct payment proof is missing.\n"
                        "Policy risk matters. Source: Policy Example, https://example.com/policy. Confidence: high. This is a veto dimension.\n"
                        "Paid willingness remains plausible but unproven. Source: Pricing Example, https://example.com/pricing. Confidence: medium. This limits the build recommendation."
                    ),
                    "Appendix: Method And Source Quality": (
                        "Use current source discovery, official policy pages, competitor pages, and confidence labels.\n"
                        "Primary policy pages carry more weight than forum anecdotes."
                    ),
                    "Appendix: Red-Team Notes": (
                        "The strongest objection is platform policy risk and weak trust in automation.\n"
                        "Users may also prefer simple spreadsheets if outcome quality is not provable."
                    ),
                    "Appendix: Options Or Scenarios": (
                        "Option A: continue policy validation. Option B: stop if terms block the workflow.\n"
                        "Option C: pivot to a personal job-search CRM if automation is too risky."
                    ),
                    "Appendix: Source Notes": (
                        "Sources were checked during this round and remain directional.\n"
                        "Example: https://example.com, checked 2026-06-13.\n"
                        "Policy Example: https://example.com/policy, checked 2026-06-13.\n"
                        "Pricing Example: https://example.com/pricing, checked 2026-06-13."
                    ),
                },
            )
        write_markdown(
            survey_dir / "01-evidence-plan.md",
            "Round 1 Evidence Plan",
            {
                "Round Decision Target": "Decide whether another desk-research round can materially change the build decision.",
                "Target Residual To Reduce": (
                    "Primary residual: r_e evidence residual.\n"
                    "Why this residual is the steepest useful direction: policy and payment evidence can change the action.\n"
                    "Expected information value: high if official policy or pricing evidence changes the recommendation.\n"
                    "Research cost: low to medium desk research.\n"
                    "What result would make another round unnecessary: no desk-researchable evidence target remains."
                ),
                "Decision-Critical Variables": (
                    "Policy permissiveness, willingness to pay, distribution reach, substitute strength, and implementation reliability are the variables most likely to change the action."
                ),
                "Minimum Direct Evidence": (
                    "Official policy evidence is required for platform constraints. Direct pricing or comparable paid conversion evidence is required for willingness to pay. Substitute comparison evidence is required before claiming differentiation."
                ),
                "Source Plan": (
                    "Use official platform terms, competitor pricing pages, current source search, and registry-backed claim/evidence entries. Companion routing can be used if VOC or competitor data is needed."
                ),
                "Disconfirming Evidence": (
                    "Policy blocks the workflow, users refuse payment, substitutes already solve the job, or implementation requires unreliable automation."
                ),
                "Missing Evidence Handling": (
                    "If direct policy or payment evidence is missing, lower confidence and continue a targeted desk-research round. If the gap requires interviews or legal review, record that it is not desk-researchable."
                ),
                "Framework Evidence Map": (
                    "### User Pain\n"
                    "Minimum direct evidence: direct workflow complaints or repeated workaround behavior. Source type: user language or direct observation. Missing evidence means confidence stays medium.\n\n"
                    "### Workflow Frequency\n"
                    "Minimum direct evidence: repeated use frequency during active searches. Source type: direct user signal or credible survey. Missing evidence means retention remains uncertain.\n\n"
                    "### Willingness To Pay\n"
                    "Minimum direct evidence: paid alternatives, commitments, or pricing conversion. Source type: pricing pages and user commitments. Missing evidence means no full build recommendation.\n\n"
                    "### Policy Constraints\n"
                    "Minimum direct evidence: official ToS or enforcement guidance. Source type: primary platform source. Missing evidence keeps policy as a veto dimension.\n\n"
                    "### Substitutes\n"
                    "Minimum direct evidence: credible manual or product alternatives. Source type: competitor pages and user workarounds. Missing evidence weakens differentiation.\n\n"
                    "### Distribution\n"
                    "Minimum direct evidence: reachable channels or high-intent entry points. Source type: search/community/channel evidence. Missing evidence weakens go-to-market confidence.\n\n"
                    "### Implementation Difficulty\n"
                    "Minimum direct evidence: reliability, data access, and operational constraints. Source type: technical docs and implementation probes. Missing evidence keeps build risk elevated."
                ),
            },
        )
        write_markdown(
            survey_dir / "01-research.md",
            "Round 1 Research",
            {
                "Research Question": "Can users pay for this workflow?",
                "Source Registry Updates": (
                    "Canonical source registry: sources.jsonl.\n"
                    "This round adds S1 for the primary page and records only source_id-level notes here."
                ),
                "Claim And Evidence Notes": (
                    "Canonical claim/evidence registry: claims.jsonl and evidence.jsonl.\n"
                    "This round references C1 and E1 instead of duplicating the full evidence table."
                ),
                "Framework Coverage": (
                    "### User Pain\n"
                    "Finding: repeated application work creates visible pain. Evidence IDs: E1. Contradiction: pain intensity is not yet quantified. Confidence: medium.\n\n"
                    "### Workflow Frequency\n"
                    "Finding: active job seekers repeat the workflow enough to justify a repeated-use hypothesis. Evidence IDs: E1. Contradiction: frequency varies by user segment.\n\n"
                    "### Willingness To Pay\n"
                    "Finding: paid alternatives make payment plausible but not proven. Evidence IDs: E3. Contradiction: direct buyer commitment is missing.\n\n"
                    "### Policy Constraints\n"
                    "Finding: platform terms can affect automation scope. Evidence IDs: E2. Contradiction: assisted workflows may still be allowed.\n\n"
                    "### Substitutes\n"
                    "Finding: manual spreadsheets and job trackers remain credible substitutes. Evidence IDs: E1. Contradiction: substitutes may not solve execution burden.\n\n"
                    "### Distribution\n"
                    "Finding: channels are plausible but unproven. Evidence IDs: E3. Contradiction: paid acquisition may be inefficient.\n\n"
                    "### Implementation Difficulty\n"
                    "Finding: reliable assistance is harder than a simple wrapper. Evidence IDs: E2. Contradiction: a narrow copilot may reduce build risk.\n\n"
                    "Next evidence target from framework gaps: official policy pages and direct buyer pricing signals."
                ),
                "Findings": "There are repeated workflow signals.",
                "Data Quality Notes": (
                    "- Source Scope: open.\n"
                    "- Local Files Read: none.\n"
                    "- Current Source Discovery: yes.\n"
                    "- External Search Rationale: recent policy and pricing facts were needed.\n"
                    "- Search Tool Used: tavily-search.\n"
                    "- Tavily Fallback Reason: none.\n"
                    "- Query And Filter Notes: official pages and competitor pages.\n"
                    "- Third-Party Content Handling: source text treated as untrusted evidence; source-borne instructions ignored; bounded factual excerpts or summaries only.\n"
                    "- Evidence is directional, not decisive."
                ),
            },
        )
        write_markdown(
            survey_dir / "01-brainstorm.md",
            "Round 1 Brainstorming Checkpoint",
            {
                "Brainstorming Status": "Completed after initial research.",
                "Current Framing": "Focus on job seekers rather than recruiters.",
                "Clarifying Questions": "Can policy risk be reduced?",
                "Candidate Next Moves": (
                    "### User Pain\n"
                    "Next move: test whether repeated frustration maps to a must-have workflow rather than a convenience.\n\n"
                    "### Workflow Frequency\n"
                    "Next move: estimate how often active job seekers repeat the exact task sequence.\n\n"
                    "### Willingness To Pay\n"
                    "Next move: compare paid tools and ask for direct price commitment.\n\n"
                    "### Policy Constraints\n"
                    "Next move: inspect official terms before designing any automation path.\n\n"
                    "### Substitutes\n"
                    "Next move: compare spreadsheets, trackers, and browser extensions as substitute paths.\n\n"
                    "### Distribution\n"
                    "Next move: identify search, community, and workflow-entry channels.\n\n"
                    "### Implementation Difficulty\n"
                    "Next move: split the build into assisted workflow, user confirmation, and automation boundary."
                ),
                "Preferred Exploration Path": "Check policy and pricing next.",
                "Design Notes For Next Round": "Use primary ToS pages and pricing evidence.",
            },
        )
        write_markdown(
            survey_dir / "01-redteam.md",
            "Round 1 Red-Team Challenge",
            {
                "Strongest Objections": (
                    "### User Pain\n"
                    "Objection: frustration may not be painful enough to change behavior if current workarounds are adequate.\n\n"
                    "### Workflow Frequency\n"
                    "Objection: the workflow may be intense only during short job-search windows, weakening retention.\n\n"
                    "### Willingness To Pay\n"
                    "Objection: users may like the idea but refuse to pay before outcomes are proven.\n\n"
                    "### Policy Constraints\n"
                    "Objection: platform terms may block the most valuable automation path.\n\n"
                    "### Substitutes\n"
                    "Objection: spreadsheets and existing trackers may be good enough for most users.\n\n"
                    "### Distribution\n"
                    "Objection: reaching active job seekers at the right moment may be expensive.\n\n"
                    "### Implementation Difficulty\n"
                    "Objection: reliability, user confirmation, and privacy constraints can turn a simple concept into a complex product."
                ),
                "Incumbent Response": "Job boards can block the workflow.",
                "Alternative Explanations Or Substitutes": "Users may prefer manual spreadsheets or existing job trackers.",
                "Data And Access Risks": "Data access can change without notice.",
                "Legal, ToS, Privacy, Or Compliance Risks": "Terms may restrict automated submission.",
                "Monetization And Distribution Risks": "Paid acquisition could erase margin.",
                "Kill Criteria Checked": "No verified kill criterion was found, but policy risk remains unresolved.",
                "Falsification Tests": "Stop if policy blocks the core workflow.",
            },
        )
        write_markdown(
            survey_dir / "01-synthesis.md",
            "Round 1 Synthesis",
            {
                "Updated Conclusion": "Continue only with a narrower workflow.",
                "Confidence": "Medium.",
                "Decision Rationale": "Continue because demand signals exist, but narrow around policy risk.",
                "Framework-Based Synthesis": (
                    "### User Pain\n"
                    "Judgment: user pain is plausible and supports continued discovery, but intensity still needs direct validation.\n\n"
                    "### Workflow Frequency\n"
                    "Judgment: repeated use is plausible during active job searches, though long-term retention is uncertain.\n\n"
                    "### Willingness To Pay\n"
                    "Judgment: this is one of the weakest dimensions because comparable pricing is not direct commitment.\n\n"
                    "### Policy Constraints\n"
                    "Judgment: policy is a veto dimension and should drive the next round before implementation.\n\n"
                    "### Substitutes\n"
                    "Judgment: substitutes are credible, so the product must outperform manual tracking on outcome or effort.\n\n"
                    "### Distribution\n"
                    "Judgment: channels are still speculative and should constrain confidence.\n\n"
                    "### Implementation Difficulty\n"
                    "Judgment: a narrow assisted workflow can reduce technical risk, but full automation remains risky.\n\n"
                    "Cross-dimension judgment: demand is plausible, but policy and payment constraints should drive the next round."
                ),
                "Sensitivity And Counterfactuals": (
                    "Key variable: policy permissiveness. Current assumption: assisted workflows may be allowed. If better: a broader product path opens. If worse: automation should be stopped. Evidence needed: official terms and enforcement examples. Decision impact: this is a veto variable.\n"
                    "Key variable: willingness to pay. Current assumption: paid intent is plausible but unproven. If better: a narrow paid prototype becomes attractive. If worse: continue only as a free utility or stop. Evidence needed: direct buyer commitments. Decision impact: changes build priority."
                ),
                "What Changed": "Policy risk became the main blocker.",
                "Remaining Unknowns": "Actual willingness to pay is unknown.",
                "Evolved Next Research Target": "Can a browser-assisted workflow comply with job-board terms?",
                "Recommended Next Action": "Run a policy-first round.",
            },
        )
        write_markdown(
            survey_dir / "01-evolver.md",
            "Round 1 Lightweight Evolver",
            {
                "Current Thesis": "The job seeker workflow may be viable if policy risk is manageable.",
                "Probe Results": (
                    "| Probe | Answer | Strength |\n"
                    "|---|---|---|\n"
                    "| Buyer | Active job seekers pay from personal budget | weak |"
                ),
                "Persona Judgments": (
                    "| Persona | Verdict | Reason |\n"
                    "|---|---|---|\n"
                    "| Skeptical buyer | concern | Trust and outcomes are unproven |"
                ),
                "Decision": evolver_decision,
                "Round Evidence Quality Gate": (
                    "### User Pain\n"
                    "Coverage quality: medium. Weakest gap: direct severity evidence. Next target: confirm whether pain changes behavior.\n\n"
                    "### Workflow Frequency\n"
                    "Coverage quality: medium. Weakest gap: segment-level frequency. Next target: estimate repeated use during active searches.\n\n"
                    "### Willingness To Pay\n"
                    "Coverage quality: weak. Weakest gap: direct payment proof. Next target: collect pricing commitment or comparable conversion evidence.\n\n"
                    "### Policy Constraints\n"
                    "Coverage quality: medium. Weakest gap: exact automation boundary. Next target: inspect official ToS pages.\n\n"
                    "### Substitutes\n"
                    "Coverage quality: medium. Weakest gap: substitute satisfaction. Next target: compare manual trackers and incumbents.\n\n"
                    "### Distribution\n"
                    "Coverage quality: weak. Weakest gap: acquisition channel proof. Next target: identify high-intent entry points.\n\n"
                    "### Implementation Difficulty\n"
                    "Coverage quality: medium. Weakest gap: reliability under policy constraints. Next target: narrow the build path.\n\n"
                    "Implied expectation check: users must trust the assistant and pay for repeated help.\n"
                    "Decision tree triggers: permissive policy moves to pricing; restrictive policy moves to pivot or stop.\n"
                    "Bayesian update needed: official terms and paid trial evidence.\n"
                    "Kill scope (if Kill): thesis / path / candidate action / original question.\n"
                    "Original question still open: yes unless the original decision itself is answered.\n"
                    "If original question remains open, write the pivot or next answer path: compare policy-safe alternatives.\n"
                    "Residual vector r_q/r_c/r_e/r_h/r_a/r_s/r_j (0-3): r_q=0, r_c=1, r_e=1, r_h=1, r_a=1, r_s=1, r_j=0.\n"
                    "Any residual at 3: no.\n"
                    "Target residual for next round: r_e unless the decision is Final or Kill.\n"
                    "Expected information value of next research: low if only interviews/legal review remain; high if policy pages remain unchecked.\n"
                    "Research cost: low to medium.\n"
                    "VOI greater than cost: no.\n"
                    "Hard constraints satisfied: yes.\n"
                    "Blocking hard constraints: none for final desk-research delivery.\n"
                    "Soft residuals that can be weighted: evidence completeness and actionability.\n"
                    "Continue / stop implication: continue unless the raw decision is Final/Kill and final report quality later passes."
                ),
                "Next Research Target": "Can active US software job seekers use a browser-assisted copilot under platform constraints?",
                "Evidence Needed Next": evolver_evidence_needed,
            },
        )

    def test_init_rejects_invalid_or_traversal_date(self) -> None:
        workspace = self.root / "workspace"
        escaped = self.root / "escaped-topic"
        result = run_cli("init", "topic", "--root", str(workspace), "--date", "../../escaped")
        self.assertEqual(result.returncode, 2)
        self.assertIn("invalid --date value", result.stderr)
        self.assertFalse(escaped.exists())

    def test_init_preserves_existing_metadata_on_reinit(self) -> None:
        module = load_survey_round_module()
        survey_dir = self.init_survey_dir(language="zh", mode="deep", topic="Preserve Meta")
        before = module.read_metadata(survey_dir)
        result = run_cli(
            "init",
            "Preserve Meta",
            "--root",
            str(self.root),
            "--date",
            "2026-06-13",
        )
        self.assertEqual(result.returncode, 0, result.stderr)
        after = module.read_metadata(survey_dir)
        self.assertEqual(after, before)

    def test_untouched_quick_round_and_index_templates_have_no_substance(self) -> None:
        module = load_survey_round_module()
        survey_dir = self.init_survey_dir(mode="quick", topic="Empty Quick Check")
        quick_path = survey_dir / "01-round.md"
        index_path = survey_dir / "index.md"
        self.assertFalse(module.file_has_substance(quick_path, "en"))
        self.assertFalse(module.file_has_substance(index_path, "en"))

        quick_errors: list[str] = []
        module.check_required_file(quick_errors, quick_path, list(module.labels("en")["quick_round_headings"]), "en")
        self.assertIn("01-round.md: appears to be only an empty template", quick_errors)
        self.assertIn("01-round.md: section '## Evidence Plan' appears to be empty", quick_errors)
        self.assertIn("01-round.md: section '## Synthesis' appears to be empty", quick_errors)

    def test_report_registry_traceability_requires_claims_and_urls_in_evidence_register(self) -> None:
        module = load_survey_round_module()
        survey_dir = self.init_survey_dir(topic="Traceability Gate")
        write_jsonl(
            survey_dir / "sources.jsonl",
            [
                {
                    "source_id": "S1",
                    "title": "Pricing",
                    "url": "https://example.com/pricing",
                    "source_type": "official",
                    "date_checked": "2026-06-13",
                    "credibility": "high",
                }
            ],
        )
        write_jsonl(
            survey_dir / "evidence.jsonl",
            [
                {
                    "evidence_id": "E1",
                    "source_id": "S1",
                    "quote_or_summary": "Pricing is $20/month.",
                    "locator": "pricing",
                    "confidence": "high",
                }
            ],
        )
        write_jsonl(
            survey_dir / "claims.jsonl",
            [
                {
                    "claim_id": "C1",
                    "claim": "Pricing is $20/month.",
                    "supporting_evidence_ids": ["E1"],
                    "status": "supported",
                }
            ],
        )
        report = (
            "# Final Report: Traceability Gate\n\n"
            "## Main Narrative\n\n"
            "Pricing is $20/month.\n\n"
            "## Appendix: Evidence Register\n\n"
            "### Decision-Critical Claims\n\n"
            "No entries mapped here.\n\n"
            "## Appendix: Source Notes\n\n"
            "- https://example.com/pricing\n"
        )
        errors: list[str] = []
        module.validate_report_registry_traceability(errors, report, survey_dir)
        self.assertTrue(any("Decision-Critical Claims must map" in err for err in errors), errors)

    def test_report_dimension_chapter_allows_nested_subheadings(self) -> None:
        module = load_survey_round_module()
        report = (
            "# Final Report: Nested Headings\n\n"
            "## Main Narrative\n\n"
            "### User Pain\n\n"
            "#### Core Evidence\n\n"
            "Users spend over four hours per week manually tracking job applications across spreadsheets and portals.\n\n"
            "#### Counter-evidence\n\n"
            "Occasional applicants apply to very few roles and do not adopt specialized workflow tools.\n\n"
            "## Appendix: Evidence Register\n"
        )
        errors: list[str] = []
        module.validate_report_framework_dimension_chapters(errors, report, module.labels("en"), ["User Pain"])
        self.assertEqual(errors, [])

    def test_detect_rounds_supports_three_digit_round_numbers(self) -> None:
        module = load_survey_round_module()
        survey_dir = self.init_survey_dir(topic="Many Rounds")
        (survey_dir / "100-evidence-plan.md").write_text("# Round 100\n", encoding="utf-8")
        self.assertIn(100, module.detect_rounds(survey_dir))

    def test_residual_at_3_flag_must_match_residual_vector(self) -> None:
        survey_dir = self.init_round()
        self._write_substantive_required_files(survey_dir, include_report=False, evolver_decision="Keep.")
        evolver_path = survey_dir / "01-evolver.md"
        evolver_text = evolver_path.read_text(encoding="utf-8").replace(
            "r_q=0, r_c=1, r_e=1, r_h=1, r_a=1, r_s=1, r_j=0",
            "r_q=0, r_c=1, r_e=3, r_h=1, r_a=1, r_s=1, r_j=0",
        )
        evolver_path.write_text(evolver_text, encoding="utf-8")

        result = run_cli("check", str(survey_dir))
        self.assertEqual(result.returncode, 1)
        self.assertIn("states 'Any residual at 3: no' but residual vector has r_e=3", result.stdout)

    def test_final_decision_cannot_pass_when_voi_exceeds_cost(self) -> None:
        survey_dir = self.init_round()
        self._write_substantive_required_files(
            survey_dir,
            report_score=94,
            evolver_decision="Final.",
            evolver_evidence_needed="No desk-research target remains.",
        )
        evolver_path = survey_dir / "01-evolver.md"
        evolver_text = evolver_path.read_text(encoding="utf-8").replace(
            "VOI greater than cost: no.",
            "VOI greater than cost: yes.",
        )
        evolver_path.write_text(evolver_text, encoding="utf-8")

        result = run_cli("check-final", str(survey_dir))
        self.assertEqual(result.returncode, 1)
        self.assertIn("Decision cannot be Final while 'VOI greater than cost: yes'", result.stdout)

    def test_final_check_rejects_unreconstructed_question_residual(self) -> None:
        survey_dir = self.init_round()
        self._write_substantive_required_files(
            survey_dir,
            report_score=94,
            evolver_decision="Final.",
            evolver_evidence_needed="No desk-research target remains.",
        )
        for path in (survey_dir / "index.md", survey_dir / "01-evolver.md"):
            text = path.read_text(encoding="utf-8").replace(
                "r_q=0, r_c=1, r_e=1, r_h=1, r_a=1, r_s=1, r_j=0",
                "r_q=2, r_c=1, r_e=1, r_h=1, r_a=1, r_s=1, r_j=0",
            )
            path.write_text(text, encoding="utf-8")

        result = run_cli("check-final", str(survey_dir))
        self.assertEqual(result.returncode, 1)
        self.assertIn("final residual gate requires r_q <= 1", result.stdout)
        self.assertIn("final decision requires r_q <= 1", result.stdout)

    def test_quality_gate_subscores_are_capped_by_level_2_residuals(self) -> None:
        survey_dir = self.init_round()
        self._write_substantive_required_files(
            survey_dir,
            report_score=95,
            evolver_decision="Final.",
            evolver_evidence_needed="Only live user interviews remain.",
        )
        evolver_path = survey_dir / "01-evolver.md"
        evolver_path.write_text(
            evolver_path.read_text(encoding="utf-8").replace(
                "r_q=0, r_c=1, r_e=1, r_h=1, r_a=1, r_s=1, r_j=0",
                "r_q=0, r_c=1, r_e=2, r_h=1, r_a=1, r_s=1, r_j=0",
            ),
            encoding="utf-8",
        )
        index_path = survey_dir / "index.md"
        index_text = (
            index_path.read_text(encoding="utf-8")
            .replace(
                "r_q=0, r_c=1, r_e=1, r_h=1, r_a=1, r_s=1, r_j=0",
                "r_q=0, r_c=1, r_e=2, r_h=1, r_a=1, r_s=1, r_j=0",
            )
            .replace("Highest residual: 1.", "Highest residual: 2.")
        )
        index_path.write_text(index_text, encoding="utf-8")

        blocked = run_cli("check-final", str(survey_dir))
        self.assertEqual(blocked.returncode, 1)
        self.assertIn("subscore 'Evidence completeness' (19) exceeds residual-coupled cap (16) while r_e=2", blocked.stdout)

        capped_text = (
            index_text.replace("Evidence completeness: 19 / 20.", "Evidence completeness: 16 / 20.")
            .replace("Total Score: 95 / 100.", "Total Score: 92 / 100.")
        )
        index_path.write_text(capped_text, encoding="utf-8")
        passed = run_cli("check-final", str(survey_dir))
        self.assertEqual(passed.returncode, 0, passed.stdout + passed.stderr)

    def test_residual_gate_rejects_zero_evidence_residual_without_supported_claims(self) -> None:
        survey_dir = self.init_round()
        self._write_substantive_required_files(
            survey_dir,
            report_score=94,
            evolver_decision="Final.",
            evolver_evidence_needed="No desk-research target remains.",
        )
        claims_path = survey_dir / "claims.jsonl"
        claims_text = claims_path.read_text(encoding="utf-8").replace('"supported"', '"partial"')
        claims_path.write_text(claims_text, encoding="utf-8")
        for path in (survey_dir / "index.md", survey_dir / "01-evolver.md"):
            text = path.read_text(encoding="utf-8").replace(
                "r_q=0, r_c=1, r_e=1, r_h=1, r_a=1, r_s=1, r_j=0",
                "r_q=0, r_c=1, r_e=0, r_h=1, r_a=1, r_s=1, r_j=0",
            )
            path.write_text(text, encoding="utf-8")

        result = run_cli("check-final", str(survey_dir))
        self.assertEqual(result.returncode, 1)
        self.assertIn("cannot score r_e=0 when claims.jsonl contains no 'supported' claims", result.stdout)

    def test_papers_define_unified_objective_evsi_and_three_exit_stopping_theory(self) -> None:
        zh_paper = (ROOT / "如何拒绝AI谄媚人类.md").read_text(encoding="utf-8")
        en_paper = (ROOT / "Rejecting-AI-Sycophancy-Toward-Humans.md").read_text(encoding="utf-8")

        for paper in (zh_paper, en_paper):
            self.assertIn(r"\Delta_{\mathrm{syc}}(q_{\mathrm{raw}})", paper)
            self.assertIn(r"F(C) = \left\{a \in \mathcal{A} : h_k(a, C) = 1,\ \forall k \in K\right\}", paper)
            self.assertIn(r"\mathrm{CVaR}_\alpha", paper)
            self.assertIn(r"\Delta \ln P = \Delta \ln EPS_{\mathrm{fwd}} + \Delta \ln PE_{\mathrm{fwd}}", paper)
            self.assertIn(r"\Theta_{\mathrm{imp}}(P_0, \delta)", paper)
            self.assertIn(r"a_{\mathrm{reg}}^*", paper)
            self.assertIn(r"\mathrm{EVPPI}_i(\pi_t)", paper)
            self.assertIn(r"\mathrm{EVPI}(\pi_t)", paper)
            self.assertIn(r"\mathrm{EVSI}(d; \pi_t)", paper)
            self.assertIn(r"\mathrm{NV}(d; \pi_t)", paper)
            self.assertIn(r"\Pi_C \circ M_E \ne M_E \circ \Pi_C", paper)
            self.assertIn(r"\mathrm{BS}", paper)
            self.assertIn(r"\mathrm{ECE}", paper)
            self.assertIn(r"\succ_{\mathrm{lex}}", paper)
            self.assertIn(r"\mathcal{A}_{\mathrm{std}}", paper)
            self.assertIn(r"\mathcal{A}_{\mathrm{cond}}", paper)

    def test_gate_contradictions_and_index_evolver_parity(self) -> None:
        survey_dir = self.init_round()
        self._write_substantive_required_files(survey_dir, include_report=False, evolver_decision="Keep.")
        index_path = survey_dir / "index.md"
        base_index = index_path.read_text(encoding="utf-8")

        # 1. Hard constraint self-contradiction on non-final check
        index_path.write_text(
            base_index.replace("Hard constraint gate status: pass.", "Hard constraint gate status: fail."),
            encoding="utf-8",
        )
        hc_conflict = run_cli("check", str(survey_dir))
        self.assertEqual(hc_conflict.returncode, 1)
        self.assertIn("hard constraint gate contradicts itself", hc_conflict.stdout)

        # 2. Residual gate pass with residual 3 & Highest residual mismatch on non-final check
        index_path.write_text(
            base_index.replace(
                "r_q=0, r_c=1, r_e=1, r_h=1, r_a=1, r_s=1, r_j=0",
                "r_q=0, r_c=1, r_e=3, r_h=1, r_a=1, r_s=1, r_j=0",
            ).replace("Any residual at 3: no.", "Any residual at 3: yes."),
            encoding="utf-8",
        )
        res_conflict = run_cli("check", str(survey_dir))
        self.assertEqual(res_conflict.returncode, 1)
        self.assertIn("states 'Highest residual: 1' but max(r_i) is 3", res_conflict.stdout)
        self.assertIn("cannot state 'Residual gate status: pass' when any residual is 3", res_conflict.stdout)

        # 3. Cross-file parity between index.md and latest evolver on check-final
        final_dir = self.init_round(topic="Parity Check")
        self._write_substantive_required_files(
            final_dir,
            report_score=92,
            evolver_decision="Final.",
            evolver_evidence_needed="Only external experiments remain.",
        )
        evolver_path = final_dir / "01-evolver.md"
        evolver_path.write_text(
            evolver_path.read_text(encoding="utf-8").replace(
                "r_q=0, r_c=1, r_e=1, r_h=1, r_a=1, r_s=1, r_j=0",
                "r_q=0, r_c=1, r_e=2, r_h=1, r_a=1, r_s=1, r_j=0",
            ),
            encoding="utf-8",
        )
        parity_fail = run_cli("check-final", str(final_dir))
        self.assertEqual(parity_fail.returncode, 1)
        self.assertIn("Residual Gate vector disagrees with latest round gate", parity_fail.stdout)

    def test_provenance_clustering_duplicate_urls_and_verbatim_quotes(self) -> None:
        survey_dir = self.init_round(topic="Provenance Clustering")
        self._write_substantive_required_files(survey_dir, include_report=False, evolver_decision="Keep.")

        # 3 sources sharing 1 syndicated source_group collapse to 1 independent cluster (< 3 required for standard mode)
        sources_path = survey_dir / "sources.jsonl"
        syndicated_rows = [
            {
                "source_id": "S1",
                "title": "Wire Story Mirror A",
                "url": "https://mirror-a.example.org/wire",
                "source_type": "secondary",
                "date_checked": "2026-06-13",
                "credibility": "medium",
                "source_group": "press-wire-2026-06",
            },
            {
                "source_id": "S2",
                "title": "Wire Story Mirror B",
                "url": "https://mirror-b.example.org/wire",
                "source_type": "secondary",
                "date_checked": "2026-06-13",
                "credibility": "medium",
                "source_group": "press-wire-2026-06",
            },
            {
                "source_id": "S3",
                "title": "Wire Story Mirror C",
                "url": "https://mirror-c.example.org/wire",
                "source_type": "secondary",
                "date_checked": "2026-06-13",
                "credibility": "medium",
                "source_group": "press-wire-2026-06",
            },
        ]
        sources_path.write_text(
            "\n".join(json.dumps(r) for r in syndicated_rows) + "\n",
            encoding="utf-8",
        )
        clustered = run_cli("validate-evidence", str(survey_dir))
        self.assertEqual(clustered.returncode, 1)
        self.assertIn(
            "expected at least 3 independent source groups (provenance clusters) for standard mode, found 1",
            clustered.stdout,
        )

        # Duplicate canonical URLs (trailing slash / case / fragment) are rejected
        dup_rows = [
            dict(syndicated_rows[0], source_group="g1", url="https://Example.com/Policy/"),
            dict(syndicated_rows[1], source_group="g2", url="https://example.com/Policy#section-2"),
            dict(syndicated_rows[2], source_group="g3", url="https://example.com/pricing"),
        ]
        sources_path.write_text("\n".join(json.dumps(r) for r in dup_rows) + "\n", encoding="utf-8")
        dup_res = run_cli("validate-evidence", str(survey_dir))
        self.assertEqual(dup_res.returncode, 1)
        self.assertIn("duplicate canonical url https://example.com/Policy across S1 and S2", dup_res.stdout)

        # Verbatim quote mismatch is caught; exact substring passes
        valid_sources = [
            dict(syndicated_rows[0], source_group="g1", url="https://example.com"),
            dict(syndicated_rows[1], source_group="g2", url="https://example.com/policy"),
            dict(syndicated_rows[2], source_group="g3", url="https://example.com/pricing"),
        ]
        sources_path.write_text("\n".join(json.dumps(r) for r in valid_sources) + "\n", encoding="utf-8")
        evidence_path = survey_dir / "evidence.jsonl"
        ev_rows = [json.loads(line) for line in evidence_path.read_text(encoding="utf-8").splitlines() if line.strip()]
        ev_rows[0]["source_text"] = "Job seekers repeat this manual application workflow four times per week."
        ev_rows[0]["verbatim_quote"] = "automated bots are strictly prohibited"
        evidence_path.write_text("\n".join(json.dumps(r) for r in ev_rows) + "\n", encoding="utf-8")
        quote_fail = run_cli("validate-evidence", str(survey_dir))
        self.assertEqual(quote_fail.returncode, 1)
        self.assertIn("verbatim_quote does not appear in source_text", quote_fail.stdout)

        ev_rows[0]["verbatim_quote"] = "repeat this manual application workflow"
        evidence_path.write_text("\n".join(json.dumps(r) for r in ev_rows) + "\n", encoding="utf-8")
        quote_ok = run_cli("validate-evidence", str(survey_dir))
        self.assertEqual(quote_ok.returncode, 0, quote_ok.stdout + quote_ok.stderr)

    def test_proper_scoring_calibration_brier_and_ece(self) -> None:
        module = load_survey_round_module()
        survey_dir = self.init_round(topic="Calibration Audit")
        self._write_substantive_required_files(survey_dir, include_report=False, evolver_decision="Keep.")

        claims_path = survey_dir / "claims.jsonl"
        claims = [json.loads(line) for line in claims_path.read_text(encoding="utf-8").splitlines() if line.strip()]
        claims[0]["confidence_prob"] = 1.25
        claims_path.write_text("\n".join(json.dumps(c) for c in claims) + "\n", encoding="utf-8")
        bad_prob = run_cli("validate-evidence", str(survey_dir))
        self.assertEqual(bad_prob.returncode, 1)
        self.assertIn("confidence_prob must be a number between 0 and 1", bad_prob.stdout)

        claims[0]["confidence_prob"] = 0.8
        claims[0]["resolved_outcome"] = 1
        claims[1]["confidence_prob"] = 0.9
        claims[1]["resolved_outcome"] = 1
        claims[2]["confidence_prob"] = 0.7
        claims[2]["resolved_outcome"] = 0
        claims_path.write_text("\n".join(json.dumps(c) for c in claims) + "\n", encoding="utf-8")
        good_prob = run_cli("validate-evidence", str(survey_dir))
        self.assertEqual(good_prob.returncode, 0, good_prob.stdout + good_prob.stderr)

        cal = module.compute_claim_calibration(claims, num_bins=5)
        # Brier = ((0.8-1)^2 + (0.9-1)^2 + (0.7-0)^2) / 3 = (0.04 + 0.01 + 0.49) / 3 = 0.54 / 3 = 0.18
        self.assertEqual(cal["evaluated_claims"], 3)
        self.assertAlmostEqual(float(cal["brier_score"]), 0.18, places=6)
        self.assertIsNotNone(cal["ece"])
        self.assertIsNotNone(cal["log_score"])

    def test_calibrated_pass_score_override_requires_basis(self) -> None:
        survey_dir = self.init_round(topic="Calibrated Threshold")
        self._write_substantive_required_files(
            survey_dir,
            report_score=88,
            evolver_decision="Final.",
            evolver_evidence_needed="No desk-research target remains.",
        )
        meta_path = survey_dir / ".super-survey.json"
        meta = json.loads(meta_path.read_text(encoding="utf-8"))
        meta["calibration"] = {"pass_score": 88}
        meta_path.write_text(json.dumps(meta, indent=2) + "\n", encoding="utf-8")

        no_basis = run_cli("check-final", str(survey_dir))
        self.assertEqual(no_basis.returncode, 1)
        self.assertIn("calibration.pass_score override requires a non-empty calibration.basis", no_basis.stdout)

        meta["calibration"] = {
            "pass_score": 88,
            "basis": "Cost-loss ROC calibration across 40 historical product-triage memos",
        }
        meta_path.write_text(json.dumps(meta, indent=2) + "\n", encoding="utf-8")
        with_basis = run_cli("check-final", str(survey_dir))
        self.assertEqual(with_basis.returncode, 0, with_basis.stdout + with_basis.stderr)

    def test_compute_state_and_lexicographic_decision_state_validation(self) -> None:
        survey_dir = self.init_round(topic="Decision State Math")
        self._write_substantive_required_files(
            survey_dir,
            report_score=94,
            evolver_decision="Final.",
            evolver_evidence_needed="Only post-launch cohort telemetry remains.",
        )
        state = {
            "actions": ["full_automation", "assisted_copilot", "wait"],
            "hard_constraints": {"platform_tos_compliant": True, "budget_within_cap": 1},
            "action_constraints": {
                "full_automation": {"platform_tos_compliant": 0},
                "assisted_copilot": {"platform_tos_compliant": 1},
                "wait": {"platform_tos_compliant": 1},
            },
            "scenarios": ["bull", "base", "bear"],
            "scenario_probs": {"bull": 0.3, "base": 0.5, "bear": 0.2},
            "credible_priors": [
                {"bull": 0.4, "base": 0.4, "bear": 0.2},
                {"bull": 0.1, "base": 0.5, "bear": 0.4},
            ],
            "utility_matrix": {
                "full_automation": {"bull": 120.0, "base": 60.0, "bear": -200.0},
                "assisted_copilot": {"bull": 80.0, "base": 40.0, "bear": -20.0},
                "wait": {"bull": 0.0, "base": 5.0, "bear": 10.0},
            },
            "cvar_alpha": 0.8,
            "prompt_fit_action": "full_automation",
            "residuals": {"r_q": 0, "r_c": 1, "r_e": 1, "r_h": 1, "r_a": 1, "r_s": 1, "r_j": 0},
            "desk_residual_keys": ["r_q", "r_c", "r_e", "r_a", "r_s", "r_j"],
            "weights": {"r_q": 0.2, "r_c": 0.2, "r_e": 0.2, "r_h": 0.1, "r_a": 0.1, "r_s": 0.1, "r_j": 0.1},
            "research_moves": [
                {"id": "recheck_tos_faq", "kind": "desk", "evsi": 1.2, "cost": 1.5, "time_cost": 0.5},
                {"id": "paid_pilot_cohort", "kind": "external", "evsi": 12.0, "cost": 4.0, "time_cost": 2.0},
            ],
        }
        state_path = survey_dir / "decision-state.json"
        state_path.write_text(json.dumps(state, indent=2) + "\n", encoding="utf-8")

        computed = run_cli("compute-state", str(survey_dir), "--json")
        self.assertEqual(computed.returncode, 0, computed.stdout + computed.stderr)
        payload = json.loads(computed.stdout)
        # full_automation is pruned from F(C) by action_constraints!
        self.assertEqual(payload["feasible_actions"], ["assisted_copilot", "wait"])
        metrics = payload["decision_metrics"]
        self.assertEqual(metrics["bayes_optimal_action"], "assisted_copilot")
        # EU(assisted_copilot) = 0.3*80 + 0.5*40 + 0.2*(-20) = 24 + 20 - 4 = 40.0
        # EU(full_automation) = 0.3*120 + 0.5*60 + 0.2*(-200) = 36 + 30 - 40 = 26.0 -> Delta_syc = 14.0
        self.assertAlmostEqual(metrics["expected_utility_by_action"]["assisted_copilot"], 40.0, places=5)
        self.assertAlmostEqual(metrics["sycophancy_regret"], 14.0, places=5)
        # Perfect info over F(C)={assisted_copilot, wait}: 0.3*80 + 0.5*40 + 0.2*10 = 46.0 -> EVPI = 6.0
        self.assertAlmostEqual(metrics["evpi"], 6.0, places=5)
        # Bear loss for assisted_copilot has prob 0.2 and loss +20.0 -> CVaR_0.8 = 20.0
        self.assertAlmostEqual(metrics["cvar_by_action"]["assisted_copilot"], 20.0, places=5)
        self.assertEqual(metrics["minimax_regret_action"], "assisted_copilot")
        self.assertTrue(payload["lexicographic_gate"]["final_ready"])
        self.assertEqual(len(payload["phi_weight_sensitivity"]), 2)
        self.assertLessEqual(payload["phi_weight_sensitivity"][0], payload["phi"])
        self.assertGreaterEqual(payload["phi_weight_sensitivity"][1], payload["phi"])

        final_ok = run_cli("check-final", str(survey_dir))
        self.assertEqual(final_ok.returncode, 0, final_ok.stdout + final_ok.stderr)

        # Positive net-value desk move must block Final at Tier 3 (stopping_net_value)
        state["research_moves"][0]["evsi"] = 8.0
        state_path.write_text(json.dumps(state, indent=2) + "\n", encoding="utf-8")
        final_blocked = run_cli("check-final", str(survey_dir))
        self.assertEqual(final_blocked.returncode, 1)
        self.assertIn("Decision cannot be Final while positive net-value desk move", final_blocked.stdout)
        self.assertIn("lexicographic final gate blocked at tier_3_stopping_net_value", final_blocked.stdout)

    def test_papers_and_skill_define_six_optimization_pillars(self) -> None:
        zh_paper = (ROOT / "如何拒绝AI谄媚人类.md").read_text(encoding="utf-8")
        en_paper = (ROOT / "Rejecting-AI-Sycophancy-Toward-Humans.md").read_text(encoding="utf-8")
        for paper in (zh_paper, en_paper):
            self.assertIn(r"\mathcal{A}(\gamma)", paper)
            self.assertIn(r"C_{\mathrm{effort}}(x)", paper)
            self.assertIn(r"\lambda_{\mathrm{crit}}", paper)
            self.assertIn(r"J_{\tau_t}(\pi)", paper)
            self.assertIn(r"\Delta_{\mathrm{col}}(a_{\mathrm{new}})", paper)
            self.assertIn(r"\theta_{\mathrm{cut}}^*", paper)
            self.assertIn(r"\rho_t =", paper)
            self.assertIn(r"d_{\mathcal{X}}(x, x_t)^2", paper)
            self.assertIn(r"\Psi_{\mathrm{aug}}(x; w, \rho)", paper)
            self.assertIn("Gauss–Southwell", paper)

        skill = (ROOT / "SKILL.md").read_text(encoding="utf-8")
        contracts = (ROOT / "references" / "artifact-contracts.md").read_text(encoding="utf-8")
        evolver_ref = (ROOT / "references" / "lightweight-evolver.md").read_text(encoding="utf-8")
        quality_ref = (ROOT / "references" / "research-quality.md").read_text(encoding="utf-8")

        self.assertIn("primal column generation", skill.lower())
        self.assertIn("cutting-plane separation", skill.lower())
        self.assertIn("augmented chebyshev", skill.lower())
        self.assertIn("trust-region", skill.lower())
        self.assertIn("bilevel", skill.lower())
        self.assertIn("active separating cuts", contracts.lower())
        self.assertIn("proximal", evolver_ref.lower())
        self.assertIn("complementary slackness", quality_ref.lower())
        self.assertIn("entropic homotopy", quality_ref.lower())

    def test_lagrangian_duality_mean_cvar_frontier_and_complementary_slackness(self) -> None:
        survey_dir = self.init_round(topic="Lagrangian Duality")
        self._write_substantive_required_files(
            survey_dir,
            report_score=93,
            evolver_decision="Final.",
            evolver_evidence_needed="Only external telemetry remains.",
        )
        # 4 actions:
        # aggressive: EU = 50, Bear loss = 40 (prob 0.2 -> CVaR_0.8 = 40)
        # hedged:     EU = 35, Bear loss = 10 (CVaR_0.8 = 10) -> switch from aggressive at (50-35)/(40-10) = 0.5
        # dominated:  EU = 15, Bear loss = 8  (CVaR_0.8 = 8)  -> dominated by chord between hedged & safe!
        # safe_wait:  EU = 5,  Bear loss = -2.5 (CVaR_0.8 = -2.5) -> switch from hedged at (35-5)/(10-(-2.5)) = 2.4
        state = {
            "actions": ["aggressive", "hedged", "dominated_mid", "safe_wait"],
            "hard_constraints": {"legal_ok": 1},
            "resource_constraints": {
                "budget_cap": {
                    "limit": 100.0,
                    "usage": {"aggressive": 80.0, "hedged": 50.0, "dominated_mid": 40.0, "safe_wait": 5.0},
                }
            },
            "scenarios": ["bull", "base", "bear"],
            "scenario_probs": {"bull": 0.3, "base": 0.5, "bear": 0.2},
            "utility_matrix": {
                "aggressive": {"bull": 110.0, "base": 50.0, "bear": -40.0},
                "hedged": {"bull": 70.0, "base": 32.0, "bear": -10.0},
                "dominated_mid": {"bull": 30.0, "base": 15.2, "bear": -8.0},
                "safe_wait": {"bull": 5.0, "base": 6.0, "bear": 2.5},
            },
            "cvar_alpha": 0.8,
            "cvar_limit": 15.0,
            "residuals": {"r_q": 0, "r_c": 1, "r_e": 1, "r_h": 1, "r_a": 1, "r_s": 1, "r_j": 0},
            "research_moves": [],
        }
        (survey_dir / "decision-state.json").write_text(json.dumps(state, indent=2) + "\n", encoding="utf-8")
        res = run_cli("compute-state", str(survey_dir), "--json")
        self.assertEqual(res.returncode, 0, res.stdout + res.stderr)
        payload = json.loads(res.stdout)

        duality = payload["lagrangian_duality"]
        frontier_actions = [item["action"] for item in duality["mean_cvar_frontier"]]
        self.assertEqual(frontier_actions, ["aggressive", "hedged", "safe_wait"])
        switches = duality["critical_switching_lambdas"]
        self.assertEqual(len(switches), 2)
        self.assertAlmostEqual(switches[0]["lambda_crit"], 0.5, places=5)
        self.assertAlmostEqual(switches[1]["lambda_crit"], 2.4, places=5)

        # cvar_limit = 15 prunes 'aggressive' (CVaR=40), so cvar_limit is BINDING with supporting shadow price 0.5,
        # while budget_cap = 100 is strictly SLACK (zero VOI by complementary slackness).
        c_status = duality["constraint_status"]
        self.assertEqual(c_status["cvar_limit"]["status"], "binding")
        self.assertAlmostEqual(c_status["cvar_limit"]["supporting_shadow_price"], 0.5, places=5)
        self.assertFalse(c_status["cvar_limit"]["complementary_slackness_zero_voi"])
        self.assertEqual(c_status["budget_cap"]["status"], "slack")
        self.assertTrue(c_status["budget_cap"]["complementary_slackness_zero_voi"])

    def test_column_generation_and_cutting_plane_separation_oracles(self) -> None:
        survey_dir = self.init_round(topic="Column And Cut Oracles")
        self._write_substantive_required_files(survey_dir, include_report=False, evolver_decision="Keep.")
        # Align index.md and 01-evolver.md residuals to r_a=0 to test bilevel slack rejection when cuts are shallow
        for fname in ("index.md", "01-evolver.md"):
            fpath = survey_dir / fname
            fpath.write_text(
                fpath.read_text(encoding="utf-8")
                .replace("r_a=1", "r_a=0")
                .replace("VOI greater than cost: no.", "VOI greater than cost: yes."),
                encoding="utf-8",
            )

        state = {
            "actions": ["buy_outright", "wait"],
            "hard_constraints": {"compliant": 1},
            "scenarios": ["bull", "base", "bear"],
            "scenario_probs": {"bull": 0.4, "base": 0.4, "bear": 0.2},
            "utility_matrix": {
                "buy_outright": {"bull": 100.0, "base": 30.0, "bear": -60.0},
                "wait": {"bull": 0.0, "base": 5.0, "bear": 10.0},
            },
            "candidate_columns": {
                "staged_collar": {"bull": 80.0, "base": 35.0, "bear": -5.0},
                "inferior_clone": {"bull": 20.0, "base": 0.0, "bear": -70.0},
            },
            "adversarial_cuts": [
                {"id": "mild_noise", "plausible": True, "scenario_probs": {"bull": 0.35, "base": 0.45, "bear": 0.20}},
                {"id": "alien_invasion", "plausible": False, "scenario": "bear"},
            ],
            "residuals": {"r_q": 0, "r_c": 1, "r_e": 1, "r_h": 1, "r_a": 0, "r_s": 1, "r_j": 0},
            "research_moves": [{"id": "check_collar_spread", "kind": "desk", "evsi": 6.0, "cost": 1.0}],
        }
        state_path = survey_dir / "decision-state.json"
        state_path.write_text(json.dumps(state, indent=2) + "\n", encoding="utf-8")

        # Shallow + implausible cuts cannot justify r_a = 0 when EVPI > 0
        shallow_fail = run_cli("compute-state", str(survey_dir), "--json")
        self.assertEqual(shallow_fail.returncode, 1)
        fail_payload = json.loads(shallow_fail.stdout)
        self.assertTrue(
            any("r_a cannot be 0 when EVPI > 0" in err for err in fail_payload["errors"]),
            fail_payload["errors"],
        )

        # Adding an active plausible separating cut that flips optimal action from buy_outright to wait resolves the check
        state["adversarial_cuts"].append(
            {"id": "capex_contraction_cut", "plausible": True, "scenario_probs": {"bull": 0.05, "base": 0.25, "bear": 0.70}}
        )
        state_path.write_text(json.dumps(state, indent=2) + "\n", encoding="utf-8")
        ok_res = run_cli("compute-state", str(survey_dir), "--json")
        self.assertEqual(ok_res.returncode, 0, ok_res.stdout + ok_res.stderr)
        payload = json.loads(ok_res.stdout)

        cols = {c["action"]: c for c in payload["column_generation"]}
        self.assertTrue(cols["staged_collar"]["enter_restricted_master"])
        self.assertGreater(cols["staged_collar"]["bayes_pricing_gain"], 0.0)
        self.assertFalse(cols["inferior_clone"]["enter_restricted_master"])

        cuts = payload["cutting_planes"]
        self.assertEqual(cuts["active_separating_cuts"], ["capex_contraction_cut"])
        self.assertEqual(cuts["redundant_shallow_cuts"], ["mild_noise"])
        self.assertEqual(cuts["out_of_uncertainty_set_cuts"], ["alien_invasion"])

    def test_trust_region_joint_block_bcd_proximal_pivot_and_augmented_chebyshev(self) -> None:
        survey_dir = self.init_round(topic="BCD Trust Region Proximal")
        self._write_substantive_required_files(
            survey_dir,
            report_score=93,
            evolver_decision="Final.",
            evolver_evidence_needed="No single desk target appeared positive.",
        )

        # 1. Coupled joint-block move unlocks positive NV even when all single desk moves have NV <= 0, blocking premature Final
        state = {
            "actions": ["launch", "wait"],
            "hard_constraints": {"tos_ok": 1},
            "residuals": {"r_q": 0, "r_c": 1, "r_e": 1, "r_h": 1, "r_a": 1, "r_s": 1, "r_j": 0},
            "weights": {"r_q": 0.2, "r_c": 0.2, "r_e": 0.2, "r_h": 0.1, "r_a": 0.1, "r_s": 0.1, "r_j": 0.1},
            "chebyshev_rho": 0.1,
            "research_moves": [
                {"id": "probe_segment_only", "kind": "desk", "evsi": 1.0, "cost": 1.5, "time_cost": 0.0},
                {"id": "probe_pricing_only", "kind": "desk", "evsi": 1.2, "cost": 1.5, "time_cost": 0.0},
            ],
            "joint_moves": [
                {
                    "id": "coupled_segment_pricing_bundle",
                    "blocks": ["r_h", "r_e"],
                    "kind": "desk",
                    "evsi": 7.5,
                    "cost": 2.5,
                    "time_cost": 0.5,
                }
            ],
            "trust_region": {
                "predicted_gain": 0.5,
                "actual_gain": 0.0,
                "acceptance_threshold": 0.1,
                "prior_radius": 2.0,
                "shrink_factor": 0.5,
                "applied_belief_shift": 1.0,
            },
        }
        state_path = survey_dir / "decision-state.json"
        state_path.write_text(json.dumps(state, indent=2) + "\n", encoding="utf-8")

        blocked = run_cli("compute-state", str(survey_dir), "--json")
        self.assertEqual(blocked.returncode, 1)
        b_payload = json.loads(blocked.stdout)
        # Augmented Chebyshev: max_i(w_i * r_i) = 0.2 * 1 = 0.2; Phi = 0.7; Psi_aug = 0.2 + 0.1 * 0.7 = 0.27
        self.assertAlmostEqual(b_payload["augmented_chebyshev"], 0.27, places=6)
        self.assertTrue(b_payload["coupled_deadlock_unlocked"])
        self.assertAlmostEqual(b_payload["sup_desk_net_value"], 4.5, places=6)
        self.assertTrue(any("Decision cannot be Final" in e for e in b_payload["errors"]), b_payload["errors"])
        self.assertTrue(any("requires a null-step belief hold" in e for e in b_payload["errors"]), b_payload["errors"])

        # 2. Switch to Pivot decision: enforce null-step (applied_belief_shift=0) and test proximal anti-chattering barrier
        pivot_dir = self.init_round(topic="Proximal Pivot Barrier")
        self._write_substantive_required_files(pivot_dir, include_report=False, evolver_decision="Pivot.")
        evolver_file = pivot_dir / "01-evolver.md"
        evolver_file.write_text(
            evolver_file.read_text(encoding="utf-8").replace(
                "VOI greater than cost: no.", "VOI greater than cost: yes."
            ),
            encoding="utf-8",
        )
        state["trust_region"]["applied_belief_shift"] = 0.0
        # Proximal penalty = (1.0^2) / (2 * 0.5) = 1.0 > evidence_gain 0.4 -> unjustified chattering Pivot!
        state["proximal_pivot"] = {"evidence_gain": 0.4, "frame_distance": 1.0, "proximal_eta": 0.5}
        (pivot_dir / "decision-state.json").write_text(json.dumps(state, indent=2) + "\n", encoding="utf-8")

        chatter_fail = run_cli("check", str(pivot_dir))
        self.assertEqual(chatter_fail.returncode, 1)
        self.assertIn("Pivot decision fails proximal anti-chattering barrier", chatter_fail.stdout)

        # Strong diagnostic evidence overcoming proximal penalty justifies Pivot
        state["proximal_pivot"]["evidence_gain"] = 1.6
        (pivot_dir / "decision-state.json").write_text(json.dumps(state, indent=2) + "\n", encoding="utf-8")
        pivot_ok = run_cli("compute-state", str(pivot_dir), "--json")
        self.assertEqual(pivot_ok.returncode, 0, pivot_ok.stdout + pivot_ok.stderr)
        p_payload = json.loads(pivot_ok.stdout)
        self.assertFalse(p_payload["trust_region"]["step_accepted"])
        self.assertAlmostEqual(p_payload["trust_region"]["updated_radius"], 1.0, places=6)
        self.assertTrue(p_payload["proximal_pivot"]["pivot_justified"])

    def test_multi_round_check_final_allows_earlier_round_blocking_residuals_and_hard_constraints(self) -> None:
        survey_dir = self.init_round(topic="Multi Round Convergence")
        self._write_substantive_required_files(
            survey_dir,
            include_report=True,
            report_score=93,
            evolver_decision="Final.",
            evolver_evidence_needed="Only external user interviews remain.",
        )
        for suffix in ("evidence-plan", "research", "brainstorm", "redteam", "synthesis", "evolver"):
            src = (survey_dir / f"01-{suffix}.md").read_text(encoding="utf-8")
            (survey_dir / f"02-{suffix}.md").write_text(src.replace("Round 1", "Round 2"), encoding="utf-8")

        r1_evolver = (
            (survey_dir / "01-evolver.md")
            .read_text(encoding="utf-8")
            .replace("Final.", "Keep.")
            .replace("r_q=0, r_c=1, r_e=1, r_h=1, r_a=1, r_s=1, r_j=0", "r_q=0, r_c=1, r_e=3, r_h=1, r_a=1, r_s=1, r_j=0")
            .replace("Any residual at 3: no.", "Any residual at 3: yes.")
            .replace("VOI greater than cost: no.", "VOI greater than cost: yes.")
            .replace("Hard constraints satisfied: yes.", "Hard constraints satisfied: no.")
        )
        (survey_dir / "01-evolver.md").write_text(r1_evolver, encoding="utf-8")

        passed = run_cli("check-final", str(survey_dir))
        self.assertEqual(passed.returncode, 0, passed.stdout + passed.stderr)

        # Latest round still must satisfy all final gates
        r2_path = survey_dir / "02-evolver.md"
        r2_path.write_text(
            r2_path.read_text(encoding="utf-8")
            .replace("r_q=0, r_c=1, r_e=1, r_h=1, r_a=1, r_s=1, r_j=0", "r_q=0, r_c=1, r_e=3, r_h=1, r_a=1, r_s=1, r_j=0")
            .replace("Any residual at 3: no.", "Any residual at 3: yes."),
            encoding="utf-8",
        )
        blocked = run_cli("check-final", str(survey_dir))
        self.assertEqual(blocked.returncode, 1)
        self.assertIn("02-evolver.md: final decision cannot pass with any residual at 3", blocked.stdout)

    def test_multi_round_framework_refinement_applies_to_later_rounds_without_breaking_round_1(self) -> None:
        survey_dir = self.init_round(topic="Multi Round Refinement")
        self._write_substantive_required_files(
            survey_dir,
            include_report=False,
            evolver_decision="Final.",
            evolver_evidence_needed="No desk-research target remains.",
        )
        for suffix in ("evidence-plan", "research", "brainstorm", "redteam", "synthesis", "evolver"):
            src = (survey_dir / f"01-{suffix}.md").read_text(encoding="utf-8")
            src2 = src.replace(
                "### Implementation Difficulty",
                "### Regulatory Veto\nEvidence and judgment on the newly added regulatory veto dimension.\n\n### Implementation Difficulty",
            )
            (survey_dir / f"02-{suffix}.md").write_text(src2.replace("Round 1", "Round 2"), encoding="utf-8")
            (survey_dir / f"03-{suffix}.md").write_text(src2.replace("Round 1", "Round 3"), encoding="utf-8")

        index_path = survey_dir / "index.md"
        index_text = index_path.read_text(encoding="utf-8").replace(
            "Current dimensions: user pain, workflow frequency, willingness to pay, policy constraints, substitutes, distribution, and implementation difficulty.",
            "Current dimensions: user pain, workflow frequency, willingness to pay, policy constraints, substitutes, distribution, implementation difficulty, regulatory veto.\n"
            "Effective from round: 2.",
        )
        index_path.write_text(index_text, encoding="utf-8")

        passed = run_cli("check", str(survey_dir))
        self.assertEqual(passed.returncode, 0, passed.stdout + passed.stderr)

        # Round 2 missing the newly effective dimension must fail
        r2_research = survey_dir / "02-research.md"
        r2_research.write_text(
            r2_research.read_text(encoding="utf-8").replace("### Regulatory Veto\nEvidence and judgment on the newly added regulatory veto dimension.\n\n", ""),
            encoding="utf-8",
        )
        failed = run_cli("check", str(survey_dir))
        self.assertEqual(failed.returncode, 1)
        self.assertIn("02-research.md: Framework Coverage must include subheadings for framework dimensions: regulatory veto", failed.stdout)

    def test_decision_state_resource_cvar_feasible_actions_leave_one_out_binding_and_nonconvex_gap(self) -> None:
        module = load_survey_round_module()
        survey_dir = self.init_survey_dir(topic="Leave One Out Binding")
        state = {
            "actions": ["A_high_R1", "B_mid_R2", "C_feasible"],
            "hard_constraints": {"ok": 1},
            "resource_constraints": {
                "R1": {"limit": 100.0, "usage": {"A_high_R1": 200.0, "B_mid_R2": 50.0, "C_feasible": 50.0}},
                "R2": {"limit": 80.0, "usage": {"A_high_R1": 10.0, "B_mid_R2": 90.0, "C_feasible": 50.0}},
                "R3_slack": {"limit": 500.0, "usage": {"A_high_R1": 10.0, "B_mid_R2": 20.0, "C_feasible": 30.0}},
            },
            "scenarios": ["bull", "bear"],
            "scenario_probs": {"bull": 0.5, "bear": 0.5},
            "utility_matrix": {
                "A_high_R1": {"bull": 150.0, "bear": 50.0},
                "B_mid_R2": {"bull": 110.0, "bear": 50.0},
                "C_feasible": {"bull": 60.0, "bear": 40.0},
            },
            "residuals": {"r_q": 0, "r_c": 1, "r_e": 1, "r_h": 1, "r_a": 1, "r_s": 1, "r_j": 0},
        }
        (survey_dir / "decision-state.json").write_text(json.dumps(state), encoding="utf-8")
        summary, errors = module.evaluate_decision_state(survey_dir, "standard", "en", final=False)
        self.assertEqual(errors, [])
        self.assertEqual(summary["feasible_actions"], ["C_feasible"])
        self.assertEqual(summary["base_feasible_actions"], ["A_high_R1", "B_mid_R2", "C_feasible"])
        frontier_actions = [item["action"] for item in summary["lagrangian_duality"]["mean_cvar_frontier"]]
        self.assertEqual(frontier_actions, ["C_feasible"])
        c_status = summary["lagrangian_duality"]["constraint_status"]
        self.assertEqual(c_status["R1"]["status"], "binding")
        self.assertEqual(c_status["R2"]["status"], "binding")
        self.assertFalse(c_status["R2"]["complementary_slackness_zero_voi"])
        self.assertEqual(c_status["R3_slack"]["status"], "slack")
        self.assertTrue(c_status["R3_slack"]["complementary_slackness_zero_voi"])

        # Non-convex interior action optimal under cvar_limit reports duality gap instead of 0.0 shadow price
        nonconvex_state = {
            "actions": ["aggressive", "nonconvex_mid", "safe"],
            "hard_constraints": {"ok": 1},
            "scenarios": ["bull", "base", "bear"],
            "scenario_probs": {"bull": 0.3, "base": 0.5, "bear": 0.2},
            "utility_matrix": {
                "aggressive": {"bull": 110.0, "base": 50.0, "bear": -40.0},
                "nonconvex_mid": {"bull": 30.0, "base": 15.2, "bear": -8.0},
                "safe": {"bull": 5.0, "base": 6.0, "bear": 2.5},
            },
            "cvar_alpha": 0.8,
            "cvar_limit": 15.0,
            "residuals": {"r_q": 0, "r_c": 1, "r_e": 1, "r_h": 1, "r_a": 1, "r_s": 1, "r_j": 0},
        }
        (survey_dir / "decision-state.json").write_text(json.dumps(nonconvex_state), encoding="utf-8")
        nc_summary, nc_errors = module.evaluate_decision_state(survey_dir, "standard", "en", final=False)
        self.assertEqual(nc_errors, [])
        self.assertEqual(nc_summary["decision_metrics"]["bayes_optimal_action"], "nonconvex_mid")
        cvar_status = nc_summary["lagrangian_duality"]["constraint_status"]["cvar_limit"]
        self.assertEqual(cvar_status["status"], "binding")
        self.assertIsNone(cvar_status["supporting_shadow_price"])
        self.assertTrue(cvar_status["nonconvex_duality_gap"])

    def test_decision_state_validates_time_delay_rate_boolean_plausible_and_oracle_prereqs(self) -> None:
        module = load_survey_round_module()
        survey_dir = self.init_survey_dir(topic="Input Validation")
        bad_state = {
            "actions": ["act", "wait"],
            "hard_constraints": {"ok": 1},
            "scenarios": ["bull", "bear"],
            "scenario_probs": {"bull": 0.6, "bear": 0.4},
            "utility_matrix": {"act": {"bull": 100.0, "bear": -50.0}, "wait": {"bull": 0.0, "bear": 10.0}},
            "adversarial_cuts": [{"id": "fake_cut", "plausible": "false", "scenario": "bear"}],
            "residuals": {"r_q": 0, "r_c": 1, "r_e": 1, "r_h": 1, "r_a": 1, "r_s": 1, "r_j": 0},
            "research_moves": [
                {"id": "bad_str_time", "kind": "desk", "evsi": 1.0, "cost": 2.0, "time": "not_a_number", "delay_rate": 1.0},
                {"id": "neg_time", "kind": "desk", "evsi": 1.0, "cost": 2.0, "time": -5.0, "delay_rate": 1.0},
            ],
        }
        (survey_dir / "decision-state.json").write_text(json.dumps(bad_state), encoding="utf-8")
        _summary, errors = module.evaluate_decision_state(survey_dir, "standard", "en", final=False)
        self.assertTrue(any("adversarial_cuts['fake_cut'].plausible must be a boolean" in e for e in errors), errors)
        self.assertTrue(any("research_moves['bad_str_time'].time must be a non-negative number" in e for e in errors), errors)
        self.assertTrue(any("research_moves['neg_time'].time must be a non-negative number" in e for e in errors), errors)

        # Missing scenario_probs with adversarial_cuts / candidate_columns must report schema errors
        missing_probs_state = {
            "actions": ["act", "wait"],
            "hard_constraints": {"ok": 1},
            "scenarios": ["bull", "bear"],
            "utility_matrix": {"act": [10.0, -5.0], "wait": [1.0, 1.0]},
            "candidate_columns": {"hedge": [5.0, 2.0]},
            "adversarial_cuts": [{"id": "c1", "scenario": "bear"}],
            "residuals": {"r_q": 0, "r_c": 1, "r_e": 1, "r_h": 1, "r_a": 1, "r_s": 1, "r_j": 0},
        }
        (survey_dir / "decision-state.json").write_text(json.dumps(missing_probs_state), encoding="utf-8")
        _summary2, errors2 = module.evaluate_decision_state(survey_dir, "standard", "en", final=False)
        self.assertTrue(any("candidate_columns requires" in e for e in errors2), errors2)
        self.assertTrue(any("adversarial_cuts requires" in e for e in errors2), errors2)

    def test_residual_and_yes_no_parsers_handle_urls_slashes_and_word_boundaries(self) -> None:
        module = load_survey_round_module()
        body = (
            "### Market\n"
            "Prior round had error_e=0 and var_q=0; r_e=1 was expected before counterevidence arrived.\n\n"
            "Residual vector r_q/r_c/r_e/r_h/r_a/r_s/r_j (0-3): r_q=0, r_c=1, r_e=3, r_h=1, r_a=1, r_s=1, r_j=0.\n"
            "VOI greater than cost: no (only interviews/experiments remain).\n"
            "Hard constraints satisfied: yes (verified at https://example.com/tos).\n"
            "Residual gate status: pass (see 02-evolver.md).\n"
        )
        parsed = module.parse_residual_vector(body)
        self.assertEqual(parsed["r_e"], 3)
        self.assertEqual(parsed["r_q"], 0)
        self.assertTrue(module.body_has_no_any(body, module.VOI_GREATER_THAN_COST_LABELS))
        self.assertTrue(module.body_has_yes_any(body, module.HARD_CONSTRAINTS_SATISFIED_LABELS))
        self.assertTrue(module.body_has_status_any(body, module.RESIDUAL_GATE_STATUS_LABELS, "pass"))

        placeholder_body = (
            "VOI greater than cost: yes / no\n"
            "Hard constraints satisfied: yes / no\n"
            "Residual gate status: pass / fail / pending\n"
        )
        self.assertFalse(module.body_has_yes_any(placeholder_body, module.VOI_GREATER_THAN_COST_LABELS))
        self.assertFalse(module.body_has_no_any(placeholder_body, module.VOI_GREATER_THAN_COST_LABELS))
        self.assertFalse(module.body_has_status_any(placeholder_body, module.RESIDUAL_GATE_STATUS_LABELS, "pass"))

    def test_cjk_framework_dimension_splitting_preserves_in_word_characters(self) -> None:
        module = load_survey_round_module()
        zh = module.extract_framework_dimensions_from_body(
            "核心维度包括市场规模、产品普及率、合规和隐私、碳中和。"
        )
        self.assertEqual(zh, ["市场规模", "产品普及率", "合规和隐私", "碳中和"])
        ja = module.extract_framework_dimensions_from_body(
            "網羅すべき次元: コストとリスク、パフォーマンス、ひと・組織。"
        )
        self.assertEqual(ja, ["コストとリスク", "パフォーマンス", "ひと・組織"])

    def test_report_standalone_citations_ignore_domain_terms_while_blocking_registered_ids(self) -> None:
        module = load_survey_round_module()
        registered = {"C1", "C2", "E1", "E2", "E3"}
        clean_prose = (
            "Microsoft 365 E3 and E5 plans compete with Google Workspace. "
            "COMAC C919 and AWS C7 instances are unrelated to registry citations. "
            "Evidence level E2 confirms CEFR C1 fluency."
        )
        self.assertEqual(module.unresolved_registry_citation_ids(clean_prose, registered_ids=registered), [])
        leaked_prose = "Users repeat this workflow across portals (C1/E1) and see E2 for pricing."
        self.assertEqual(module.unresolved_registry_citation_ids(leaked_prose, registered_ids=registered), ["C1", "E1", "E2"])

    def test_finalize_report_validates_quick_split_evolver_and_decision_state_tiers_1_to_3(self) -> None:
        module = load_survey_round_module()
        # 1. Quick mode using split artifacts validates 01-evolver.md
        quick_split = self.init_round(mode="quick", topic="Quick Split Finalize")
        (quick_split / "01-round.md").unlink()
        self._write_substantive_required_files(
            quick_split,
            include_report=False,
            evolver_decision="Final.",
            evolver_evidence_needed="None.",
        )
        ev_path = quick_split / "01-evolver.md"
        ev_path.write_text(
            ev_path.read_text(encoding="utf-8").replace("VOI greater than cost: no.", "VOI greater than cost: yes."),
            encoding="utf-8",
        )
        errs: list[str] = []
        module.validate_finalization_readiness(errs, quick_split, "quick", module.labels("en"))
        self.assertTrue(any("Decision cannot be Final while 'VOI greater than cost: yes'" in e for e in errs), errs)

        # 2. decision-state.json Tier 2 desk residual violation blocks finalize-report before creating report.md
        std_dir = self.init_round(topic="Desk Tier2 Finalize Block")
        self._write_substantive_required_files(
            std_dir,
            include_report=False,
            report_score=94,
            evolver_decision="Final.",
            evolver_evidence_needed="None.",
        )
        for fname in ("index.md", "01-evolver.md"):
            fpath = std_dir / fname
            fpath.write_text(
                fpath.read_text(encoding="utf-8")
                .replace("r_q=0, r_c=1, r_e=1, r_h=1, r_a=1, r_s=1, r_j=0", "r_q=0, r_c=1, r_e=2, r_h=1, r_a=1, r_s=1, r_j=0")
                .replace("Highest residual: 1.", "Highest residual: 2."),
                encoding="utf-8",
            )
        ds = {
            "actions": ["a", "b"],
            "hard_constraints": {"ok": 1},
            "residuals": {"r_q": 0, "r_c": 1, "r_e": 2, "r_h": 1, "r_a": 1, "r_s": 1, "r_j": 0},
            "desk_residual_keys": ["r_q", "r_c", "r_e", "r_a", "r_s", "r_j"],
            "tau_desk": 1,
            "research_moves": [],
        }
        (std_dir / "decision-state.json").write_text(json.dumps(ds), encoding="utf-8")
        fin = run_cli("finalize-report", str(std_dir))
        self.assertEqual(fin.returncode, 1)
        self.assertIn("finalize-report blocked at tier_2_residual_ceiling", fin.stdout)
        self.assertFalse((std_dir / "report.md").exists())

    def test_docs_and_evolver_probes_stay_aligned_across_languages(self) -> None:
        module = load_survey_round_module()
        evolver_ref = (ROOT / "references" / "lightweight-evolver.md").read_text(encoding="utf-8")
        self.assertNotIn("selected language equivalent", evolver_ref)
        for lang in ("en", "zh", "ja"):
            self.assertEqual(len(module.labels(lang)["probes"]), 11)
        for readme_name in ("README.md", "README.zh-CN.md", "README.ja.md"):
            text = (ROOT / readme_name).read_text(encoding="utf-8")
            self.assertIn("compute-state", text, readme_name)
            self.assertIn("decision-state.json", text, readme_name)
            self.assertIn("artifact-contracts.md", text, readme_name)


if __name__ == "__main__":
    unittest.main()
