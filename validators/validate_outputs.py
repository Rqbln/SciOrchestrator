#!/usr/bin/env python3
"""
SciOrchestrator output validation (Phase 1: JSON schema; Phase 3: LaTeX compile).

Usage:
  python validators/validate_outputs.py --json path/to/critic_output.json --schema critic
  python validators/validate_outputs.py --tex manuscript/main.tex  # Phase 3
"""

from __future__ import annotations

import argparse
import json
import subprocess
import sys
from pathlib import Path

REPO_ROOT = Path(__file__).resolve().parents[1]
SCHEMA_MAP = {
    "critic": REPO_ROOT / "schemas" / "critic_output.schema.json",
    "recommendation": REPO_ROOT / "schemas" / "recommendation_output.schema.json",
    "tuning": REPO_ROOT / "schemas" / "tuning_output.schema.json",
}


def validate_json_minimal(data: dict, schema_name: str) -> list[str]:
    """Lightweight required-field check without jsonschema dependency."""
    errors: list[str] = []
    if schema_name == "critic":
        for key in [
            "novelty",
            "technical_validity",
            "clarity",
            "reproducibility",
            "impact",
            "fatal_flaws",
            "major_issues",
            "minor_issues",
        ]:
            if key not in data:
                errors.append(f"Missing required key: {key}")
        for dim in ["novelty", "technical_validity", "clarity", "reproducibility", "impact"]:
            if dim in data:
                d = data[dim]
                if not isinstance(d, dict) or "score" not in d or "summary" not in d:
                    errors.append(f"Invalid dimension: {dim}")
    elif schema_name == "recommendation":
        if "recommendations" not in data:
            errors.append("Missing recommendations array")
    elif schema_name == "tuning":
        for key in ["changes_applied", "warnings"]:
            if key not in data:
                errors.append(f"Missing required key: {key}")
    return errors


def validate_tex_compile(tex_path: Path) -> list[str]:
    """Phase 3: run latexmk if available."""
    errors: list[str] = []
    if not tex_path.exists():
        return [f"TeX file not found: {tex_path}"]
    try:
        subprocess.run(
            ["latexmk", "-pdf", "-interaction=nonstopmode", str(tex_path)],
            check=True,
            capture_output=True,
            text=True,
            cwd=tex_path.parent,
        )
    except FileNotFoundError:
        errors.append("latexmk not installed; skip compile or install TeX Live.")
    except subprocess.CalledProcessError as e:
        errors.append(f"LaTeX compilation failed:\n{e.stderr[-2000:]}")
    return errors


def main() -> int:
    parser = argparse.ArgumentParser(description="Validate SciOrchestrator outputs")
    parser.add_argument("--json", type=Path, help="JSON output file to validate")
    parser.add_argument(
        "--schema",
        choices=list(SCHEMA_MAP.keys()),
        help="Schema type when using --json",
    )
    parser.add_argument("--tex", type=Path, help="LaTeX file to compile (Phase 3)")
    args = parser.parse_args()

    if args.json:
        if not args.schema:
            print("Error: --schema required with --json", file=sys.stderr)
            return 1
        data = json.loads(args.json.read_text())
        errors = validate_json_minimal(data, args.schema)
        if errors:
            for e in errors:
                print(f"FAIL: {e}")
            return 1
        print(f"OK: {args.json} passes minimal {args.schema} validation")
        return 0

    if args.tex:
        errors = validate_tex_compile(args.tex)
        if errors:
            for e in errors:
                print(f"FAIL: {e}")
            return 1
        print(f"OK: {args.tex} compiled")
        return 0

    parser.print_help()
    return 1


if __name__ == "__main__":
    sys.exit(main())
