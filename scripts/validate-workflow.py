#!/usr/bin/env python3
"""
Validate a WorkflowCapture YAML file against the contract defined in
skills/workflow-capture.md.

Usage:
    python3 scripts/validate-workflow.py <path-to-workflow.yaml>

Exit codes:
    0 - valid
    1 - file invalid (contract violations printed to stderr)
    2 - file missing or unreadable
"""
import sys
from pathlib import Path

try:
    import yaml
except ImportError:
    print("ERROR: PyYAML not installed. Run: pip install pyyaml", file=sys.stderr)
    sys.exit(2)

REQUIRED_TOP_LEVEL = [
    "marketer",
    "workflow_name",
    "captured_at",
    "frequency",
    "trigger",
    "inputs",
    "tools_touched",
    "pain_points",
    "output",
    "three_seams",
]

VALID_FREQUENCIES = {"daily", "weekly", "biweekly", "monthly", "ad-hoc"}

VALID_SEAM_IDS = {
    "repeated_input_collection",
    "judgment_light_formatting",
    "multi_tool_context_switching",
}

VALID_LEVERAGE = {"low", "medium", "high"}


def validate(path: Path) -> list[str]:
    """Return a list of error strings. Empty list means valid."""
    errors: list[str] = []

    try:
        with path.open() as f:
            data = yaml.safe_load(f)
    except Exception as e:
        return [f"Failed to parse YAML: {e}"]

    if not isinstance(data, dict):
        return ["Top-level must be a mapping (key: value pairs)"]

    # Required top-level keys
    for key in REQUIRED_TOP_LEVEL:
        if key not in data:
            errors.append(f"Missing required field: {key}")

    if errors:  # bail before deeper checks if structure is broken
        return errors

    # Frequency enum
    if data["frequency"] not in VALID_FREQUENCIES:
        errors.append(
            f"frequency must be one of {sorted(VALID_FREQUENCIES)}, got {data['frequency']!r}"
        )

    # Inputs
    inputs = data["inputs"]
    if not isinstance(inputs, list) or len(inputs) < 1:
        errors.append("inputs must be a list with at least 1 item")
    else:
        for i, item in enumerate(inputs):
            if not isinstance(item, dict):
                errors.append(f"inputs[{i}] must be a mapping")
                continue
            if "source" not in item:
                errors.append(f"inputs[{i}] missing 'source'")
            if "type" not in item:
                errors.append(f"inputs[{i}] missing 'type'")

    # Tools touched
    if not isinstance(data["tools_touched"], list) or len(data["tools_touched"]) < 1:
        errors.append("tools_touched must be a list with at least 1 item")

    # Pain points
    if not isinstance(data["pain_points"], list) or len(data["pain_points"]) < 1:
        errors.append("pain_points must be a list with at least 1 item")

    # Output
    output = data["output"]
    if not isinstance(output, dict):
        errors.append("output must be a mapping")
    else:
        if "format" not in output:
            errors.append("output missing 'format'")
        if "destination" not in output:
            errors.append("output missing 'destination'")

    # Three seams
    seams = data["three_seams"]
    if not isinstance(seams, list) or not (1 <= len(seams) <= 3):
        errors.append("three_seams must be a list of 1 to 3 items")
    else:
        for i, seam in enumerate(seams):
            if not isinstance(seam, dict):
                errors.append(f"three_seams[{i}] must be a mapping")
                continue
            if seam.get("id") not in VALID_SEAM_IDS:
                errors.append(
                    f"three_seams[{i}].id must be one of {sorted(VALID_SEAM_IDS)}, "
                    f"got {seam.get('id')!r}"
                )
            if seam.get("leverage") not in VALID_LEVERAGE:
                errors.append(
                    f"three_seams[{i}].leverage must be one of {sorted(VALID_LEVERAGE)}, "
                    f"got {seam.get('leverage')!r}"
                )
            if "description" not in seam:
                errors.append(f"three_seams[{i}] missing 'description'")

    return errors


def main() -> int:
    if len(sys.argv) != 2:
        print(__doc__, file=sys.stderr)
        return 2

    path = Path(sys.argv[1])
    if not path.exists():
        print(f"ERROR: file not found: {path}", file=sys.stderr)
        return 2

    errors = validate(path)
    if errors:
        print(f"INVALID — {len(errors)} contract violation(s) in {path}:", file=sys.stderr)
        for e in errors:
            print(f"  - {e}", file=sys.stderr)
        return 1

    print(f"OK — {path} conforms to WorkflowCapture contract")
    return 0


if __name__ == "__main__":
    sys.exit(main())
