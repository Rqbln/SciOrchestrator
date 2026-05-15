#!/usr/bin/env python3
"""
SciOrchestrator workflow orchestrator (Phase 1 stub).

Sequential pipeline:
  contribution_lock -> venue_analysis -> draft -> critic -> recommendation -> tuning -> validate

Full automation is planned for Phase 2–3. This stub documents the intended flow and
can be extended to invoke LLM APIs or CLI agents.
"""

from __future__ import annotations

from dataclasses import dataclass
from enum import Enum
from pathlib import Path
from typing import Optional

REPO_ROOT = Path(__file__).resolve().parents[1]
CONFERENCE_PAPERS = REPO_ROOT / "conference-papers"
VENUE_PROFILE = REPO_ROOT / "venue-profile.yaml"
SCHEMAS = REPO_ROOT / "schemas"
PROMPTS = REPO_ROOT / "prompts"


class Confidence(str, Enum):
    HIGH = "high"
    MEDIUM = "medium"
    LOW = "low"


class Step(str, Enum):
    CONTRIBUTION_LOCK = "contribution_lock"
    VENUE_ANALYSIS = "venue_analysis"
    DRAFT = "draft"
    CRITIC = "critic"
    RECOMMENDATION = "recommendation"
    TUNING = "tuning"
    VALIDATE = "validate"


@dataclass
class PipelineState:
    contribution: Optional[str] = None
    confidence: Optional[Confidence] = None
    venue_profile_path: Path = VENUE_PROFILE
    halted: bool = False
    halt_reason: Optional[str] = None


def check_conference_papers(min_count: int = 3) -> tuple[bool, str]:
    pdfs = list(CONFERENCE_PAPERS.glob("*.pdf"))
    if len(pdfs) < min_count:
        return False, (
            f"Need at least {min_count} PDFs in conference-papers/ "
            f"(found {len(pdfs)}). See docs/conference-adaptation.md."
        )
    return True, f"Found {len(pdfs)} reference paper(s)."


def contribution_lock(contribution: str, confidence: Confidence) -> PipelineState:
    state = PipelineState(contribution=contribution, confidence=confidence)
    if confidence == Confidence.LOW:
        state.halted = True
        state.halt_reason = (
            "Contribution ambiguous. Ask ≤2 clarification questions; do not generate LaTeX."
        )
    return state


def run_pipeline(contribution: str, confidence: str = "high") -> PipelineState:
    """Execute checks for Phase 1 stub; extend for full agent integration."""
    conf = Confidence(confidence)
    state = contribution_lock(contribution, conf)
    if state.halted:
        return state

    ok, msg = check_conference_papers()
    if not ok:
        state.halted = True
        state.halt_reason = msg
        return state

    print(f"[orchestrator] {msg}")
    print("[orchestrator] Next steps (manual/agent): venue_analysis -> draft -> critic -> ...")
    return state


if __name__ == "__main__":
    import sys

    if len(sys.argv) < 2:
        print("Usage: python validators/orchestrator.py \"<one-sentence contribution>\" [high|medium|low]")
        sys.exit(1)

    contrib = sys.argv[1]
    conf = sys.argv[2] if len(sys.argv) > 2 else "high"
    result = run_pipeline(contrib, conf)
    if result.halted:
        print(f"HALTED: {result.halt_reason}")
        sys.exit(2)
    print("OK: prerequisites met. Invoke sci-orchestrator skill for drafting.")
