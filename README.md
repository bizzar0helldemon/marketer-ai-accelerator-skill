# Marketer AI Accelerator Skill

A Claude Code skill that embeds with a marketer, captures a high-leverage workflow, generates a custom skill that automates it, and tracks the marketer's progression along a maturity model — *awareness → first win → regular integration → full transformation → self-sufficiency*.

Built from three composable primitives that can be reused independently across different marketers, workflows, and cohorts.

## Quick Start (CLI)

1. Add this project to Claude Code:
   ```
   claude --add-dir /path/to/marketer-ai-accelerator-skill
   ```

2. Run the full Day-1 loop on a marketer:
   ```
   Embed with Maya from Product Marketing. Her highest-pain workflow is the
   weekly launch announcement.
   ```

3. Find the outputs in:
   - `workflows/maya/launch-announcement.yaml`
   - `generated-skills/maya/launch-announcement/SKILL.md`
   - `checkpoints/{today}/maya.md`

You can also invoke any primitive on its own:

```
Capture Maya's launch-announcement workflow.
Scaffold a first-win skill from workflows/maya/launch-announcement.yaml.
Check Maya's maturity progress.
```

## Architecture

Built from three composable primitives, each independently reusable. The orchestrator ([SKILL.md](SKILL.md)) wires them into a single Day-1 loop:

```
Marketer + Workflow --> [ Capture ] --> [ Scaffold ] --> [ Checkpoint ] --> Maturity report
                        workflow-       skill-           maturity-
                        capture.md      scaffold.md      checkpoint.md

Outputs:
  Capture     --> workflows/{marketer}/{workflow}.yaml
  Scaffold    --> generated-skills/{marketer}/{skill}/SKILL.md
  Checkpoint  --> checkpoints/{date}/{marketer}.md + cohort-patterns.md
```

| Primitive | Input | Output | Reuse Potential |
|-----------|-------|--------|-----------------|
| **Capture** | Marketer + free-text workflow description | Structured `workflow.yaml` with three highest-leverage seams flagged | Workflow audits, role transitions, onboarding interviews |
| **Scaffold** | `workflow.yaml` + maturity tier | Tailored Claude Code skill at the right tier (first-win / regular-integration / full-transformation) | Any workflow capture from any source — agency intake, internal request form, etc. |
| **Checkpoint** | Marketer ID + their workflows/skills history | Maturity-model checkpoint + cohort-pattern delta | Any role transition (sales, eng, ops) where progression matters |

For architectural decisions and design rationale, see [DESIGN.md](DESIGN.md).

Each primitive lives in `skills/` with its own input/output contract. A shared [voice guide](skills/voice.md) keeps the coaching tone consistent across any composition.

## The maturity model

The skill encodes Stripe's marketer-progression maturity model directly:

| Tier | What it looks like | What the skill does at this tier |
|------|--------------------|-----------------------------------|
| **Awareness** | Marketer has heard of AI, has not used it for work | Capture only — surface the workflow, plant the seed |
| **First win** | Marketer has had one successful AI-assisted output | Scaffold a single-shot skill they can re-run weekly |
| **Regular integration** | AI is part of 2+ workflows | Scaffold a templated, voice-aware skill; capture more workflows |
| **Full transformation** | AI is the default mode of working | Scaffold composable, multi-primitive skills the marketer can iterate on |
| **Self-sufficiency** | The marketer builds their own | Pair them with newer marketers as a peer mentor — recommend cohort patterns |

Tier is computed automatically from artifact counts and recency in `workflows/`, `generated-skills/`, and `checkpoints/`. See [skills/maturity-checkpoint.md](skills/maturity-checkpoint.md) for the scoring rules.

## Worked example — Maya

The repo ships with a fully worked example so reviewers can see the full Day-1 loop without running the skill themselves. **If you only have 5 minutes, read [WORKED-EXAMPLE.md](WORKED-EXAMPLE.md)** — it walks the full pipeline file-by-file.

- **Sample marketer:** Maya — Product Marketing, ~6 months in
- **Sample workflow:** Weekly launch-announcement drafting
- **Reading guide (start here):** [WORKED-EXAMPLE.md](WORKED-EXAMPLE.md)
- **Captured workflow:** [examples/maya/launch-announcement.yaml](examples/maya/launch-announcement.yaml)
- **Generated skill (first-win tier):** [examples/maya/generated-skill/SKILL.md](examples/maya/generated-skill/SKILL.md)
- **Maturity checkpoint:** [examples/maya/checkpoint.md](examples/maya/checkpoint.md)
- **Cohort source fixture:** [examples/cohort-patterns-source.yaml](examples/cohort-patterns-source.yaml)
- **Cohort pattern delta:** [examples/cohort-patterns.md](examples/cohort-patterns.md)

All artifacts are committed to this repo. `bash scripts/verify.sh` confirms 22/22 conformance checks (file presence + contract validation on every fixture).

## Beyond marketing

The primitives in this project are not marketing-specific. Each one maps to a workflow that any embedded-AI practitioner already runs:

- **Capture** can intake any role's manual workflow — sales discovery calls, support ticket triage, eng on-call rituals.
- **Scaffold** can generate a skill at any of the maturity tiers from any structured workflow input.
- **Checkpoint** can score any progression rubric — sales rep ramp, on-call readiness, content-team velocity.

Small pieces that combine into capabilities the embedded practitioner did not have to design from scratch.

## Why this is the right artifact for this application

This skill is the working proof-of-concept that the JD explicitly says it values over a polished deck. The three primitives correspond directly to the three core JD asks:

| JD ask | Primitive |
|---|---|
| "Identify and document high-leverage workflow transformations within marketing teams" | Primitive 1 — Capture |
| "Build custom tools, agents, automations, and skills for individual marketers" | Primitive 2 — Scaffold |
| "Track each marketer's progress along a maturity model and recognize patterns across the cohort" | Primitive 3 — Checkpoint |

A reviewer can clone the repo, install the skill, run the Day-1 loop on a sample marketer, and see exactly what the role's first month looks like. The same pattern that shipped the [TLDR Demo Skill](https://github.com/bizzar0helldemon/tldr-newsletter-briefing-skill) ships this one — composable primitives, structured contracts between them, and a worked example that proves the whole pipeline runs.

## About

**Stephen Harrow** — AI Integration Consultant. Builds Claude Skills, composable AI workflows, and persistent knowledge layers for working teams. Author of the [Claude Brain Toolkit](https://github.com/bizzar0helldemon/claude-brain-toolkit) — the open-source persistent knowledge layer for Claude Code.

- GitHub: [bizzar0helldemon](https://github.com/bizzar0helldemon)
- LinkedIn: [steve-harrow](https://www.linkedin.com/in/steve-harrow-324088383/)

Built as a working POC for the Stripe Forward Deployed AI Accelerator (Marketing) role — the exact kind of embedded, composable, marketer-facing tooling the position calls for.
