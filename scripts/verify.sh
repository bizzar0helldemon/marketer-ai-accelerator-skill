#!/usr/bin/env bash
# Install verification for the Marketer AI Accelerator Skill.
# Checks that the repo is structurally complete enough to invoke.
# Run from the repo root: bash scripts/verify.sh

set -uo pipefail

REPO_ROOT="$(cd "$(dirname "${BASH_SOURCE[0]}")/.." && pwd)"
cd "$REPO_ROOT"

PASS=0
FAIL=0

check() {
  local label="$1"
  local path="$2"
  if [[ -e "$path" ]]; then
    echo "[OK] $label"
    PASS=$((PASS + 1))
  else
    echo "[MISSING] $label  ($path)"
    FAIL=$((FAIL + 1))
  fi
}

echo "Verifying Marketer AI Accelerator Skill at: $REPO_ROOT"
echo "---"

check "SKILL.md present"                   "SKILL.md"
check "README.md present"                  "README.md"
check "DESIGN.md present"                  "DESIGN.md"
check "CLAUDE.md present"                  "CLAUDE.md"
check "SETUP.md present"                   "SETUP.md"
check "Primitive 1 (workflow-capture)"     "skills/workflow-capture.md"
check "Primitive 2 (skill-scaffold)"       "skills/skill-scaffold.md"
check "Primitive 3 (maturity-checkpoint)"  "skills/maturity-checkpoint.md"
check "Voice guide present"                "skills/voice.md"
check "Output dir: workflows/"             "workflows"
check "Output dir: generated-skills/"      "generated-skills"
check "Output dir: checkpoints/"           "checkpoints"
check "Examples dir present"               "examples"

echo "---"

# Worked example checks. These tighten as later sessions land.
WORKED_YAML="examples/maya/launch-announcement.yaml"
if [[ -f "$WORKED_YAML" ]]; then
  echo "[OK] Worked example: Maya workflow capture present"
  PASS=$((PASS + 1))

  # Contract-conformance check (only runs if PyYAML is available).
  if python3 -c "import yaml" 2>/dev/null; then
    if python3 scripts/validate-workflow.py "$WORKED_YAML" > /dev/null 2>&1; then
      echo "[OK] Worked example: WorkflowCapture contract validation"
      PASS=$((PASS + 1))
    else
      echo "[FAIL] Worked example: WorkflowCapture contract violations:"
      python3 scripts/validate-workflow.py "$WORKED_YAML" 2>&1 | sed 's/^/        /'
      FAIL=$((FAIL + 1))
    fi
  else
    echo "[SKIP] Contract validation — install PyYAML to enable: pip install pyyaml"
  fi
else
  echo "[PENDING] Worked example: Maya workflow capture — lands in Session 2"
fi

# Session 5 deliverables — soft pending until then.
WORKED_SKILL="examples/maya/generated-skill/SKILL.md"
if [[ -f "$WORKED_SKILL" ]]; then
  echo "[OK] Worked example: generated skill for Maya present"
  PASS=$((PASS + 1))

  if python3 -c "import yaml" 2>/dev/null; then
    if python3 scripts/validate-skill.py "$WORKED_SKILL" > /dev/null 2>&1; then
      echo "[OK] Worked example: GeneratedSkill contract validation"
      PASS=$((PASS + 1))
    else
      echo "[FAIL] Worked example: GeneratedSkill contract violations:"
      python3 scripts/validate-skill.py "$WORKED_SKILL" 2>&1 | sed 's/^/        /'
      FAIL=$((FAIL + 1))
    fi
  fi
else
  echo "[PENDING] Worked example: generated skill for Maya — lands in Session 3/5"
fi
if [[ -f "examples/maya/checkpoint.md" ]]; then
  echo "[OK] Worked example: Maya maturity checkpoint present"
  PASS=$((PASS + 1))

  # Soft structural check on the checkpoint markdown.
  if grep -q "^## Tier signals" "examples/maya/checkpoint.md" \
     && grep -q "^## Tier rationale" "examples/maya/checkpoint.md" \
     && grep -q "^## Recommended next workflow" "examples/maya/checkpoint.md"; then
    echo "[OK] Worked example: checkpoint contains required sections"
    PASS=$((PASS + 1))
  else
    echo "[FAIL] Worked example: checkpoint missing required sections (tier signals / tier rationale / recommended next workflow)"
    FAIL=$((FAIL + 1))
  fi
else
  echo "[PENDING] Worked example: Maya maturity checkpoint — lands in Session 4/5"
fi

if [[ -f "examples/cohort-patterns.md" ]]; then
  echo "[OK] Worked example: cohort patterns present"
  PASS=$((PASS + 1))
else
  echo "[PENDING] Worked example: cohort patterns — lands in Session 4"
fi

if [[ -f "examples/cohort-patterns-source.yaml" ]]; then
  echo "[OK] Worked example: cohort source fixture present"
  PASS=$((PASS + 1))

  # Sanity check: must parse as YAML and have a top-level cohort: list.
  if python3 -c "import yaml" 2>/dev/null; then
    if python3 -c "import sys, yaml; d = yaml.safe_load(open('examples/cohort-patterns-source.yaml')); sys.exit(0 if isinstance(d, dict) and isinstance(d.get('cohort'), list) and len(d['cohort']) >= 1 else 1)" 2>/dev/null; then
      echo "[OK] Worked example: cohort source parses with cohort: list"
      PASS=$((PASS + 1))
    else
      echo "[FAIL] Worked example: cohort source must parse as YAML with a non-empty cohort: list at the top level"
      FAIL=$((FAIL + 1))
    fi
  fi
else
  echo "[PENDING] Worked example: cohort source fixture — lands in Session 4"
fi

echo "---"
echo "Pass: $PASS   Fail: $FAIL"

if [[ "$FAIL" -eq 0 ]]; then
  echo
  echo "Repo is structurally complete. To run:"
  echo "  claude --add-dir $REPO_ROOT"
  echo "  Then ask: 'Run the Day-1 loop on Maya from Product Marketing.'"
  exit 0
else
  echo
  echo "Repo is missing files. Build out the indicated paths and re-run."
  exit 1
fi
