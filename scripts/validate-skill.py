#!/usr/bin/env python3
"""
Validate a generated SKILL.md against the GeneratedSkill conformance contract
defined in skills/skill-scaffold.md.

A valid generated SKILL.md must have:
  1. YAML frontmatter delimited by --- on lines 1 and N
  2. Frontmatter contains: name (kebab-case), description (non-empty),
     allowed-tools (non-empty)
  3. Body contains at least one markdown heading

Usage:
    python3 scripts/validate-skill.py <path-to-SKILL.md>

Exit codes:
    0 - valid
    1 - file invalid (contract violations printed to stderr)
    2 - file missing or unreadable
"""
import re
import sys
from pathlib import Path

try:
    import yaml
except ImportError:
    print("ERROR: PyYAML not installed. Run: pip install pyyaml", file=sys.stderr)
    sys.exit(2)

KEBAB_CASE = re.compile(r"^[a-z][a-z0-9]*(-[a-z0-9]+)*$")
HEADING = re.compile(r"^#{1,6}\s+\S", re.MULTILINE)


def split_frontmatter(text: str) -> tuple[str | None, str]:
    """Return (frontmatter_string, body_string) or (None, body) if no frontmatter."""
    if not text.startswith("---\n"):
        return None, text
    # Find the closing ---
    rest = text[4:]
    end_idx = rest.find("\n---\n")
    if end_idx == -1:
        end_idx = rest.find("\n---")  # tolerate no trailing newline
        if end_idx == -1:
            return None, text
        return rest[:end_idx], rest[end_idx + 4:]
    return rest[:end_idx], rest[end_idx + 5:]


def validate(path: Path) -> list[str]:
    errors: list[str] = []

    try:
        text = path.read_text()
    except Exception as e:
        return [f"Failed to read file: {e}"]

    if not text.strip():
        return ["File is empty"]

    fm_str, body = split_frontmatter(text)
    if fm_str is None:
        return ["Missing YAML frontmatter (file must start with --- and contain a closing ---)"]

    try:
        fm = yaml.safe_load(fm_str)
    except Exception as e:
        return [f"Frontmatter is not valid YAML: {e}"]

    if not isinstance(fm, dict):
        return ["Frontmatter must be a mapping (key: value pairs)"]

    # Required frontmatter fields
    for key in ("name", "description", "allowed-tools"):
        if key not in fm:
            errors.append(f"Frontmatter missing required field: {key}")

    if errors:
        return errors

    # name must be kebab-case
    name = fm["name"]
    if not isinstance(name, str) or not KEBAB_CASE.match(name):
        errors.append(
            f"Frontmatter 'name' must be kebab-case (lowercase letters, digits, hyphens), got: {name!r}"
        )

    # description must be a non-empty string (YAML > or | folded counts)
    desc = fm["description"]
    if not isinstance(desc, str) or not desc.strip():
        errors.append("Frontmatter 'description' must be a non-empty string")
    elif len(desc.strip()) < 30:
        errors.append(
            f"Frontmatter 'description' is too short ({len(desc.strip())} chars); "
            "Claude Code uses this for skill auto-discovery — write 2-4 sentences naming when to use this skill"
        )

    # allowed-tools must be a non-empty string or list
    tools = fm["allowed-tools"]
    if isinstance(tools, str):
        tool_list = [t.strip() for t in tools.split(",") if t.strip()]
    elif isinstance(tools, list):
        tool_list = [str(t).strip() for t in tools if str(t).strip()]
    else:
        tool_list = []
    if not tool_list:
        errors.append("Frontmatter 'allowed-tools' must be a non-empty list or comma-separated string")

    # Body must contain at least one markdown heading
    if not HEADING.search(body):
        errors.append("Body must contain at least one markdown heading (e.g., '# Skill name')")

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

    print(f"OK — {path} conforms to GeneratedSkill contract")
    return 0


if __name__ == "__main__":
    sys.exit(main())
