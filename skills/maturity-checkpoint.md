# Maturity Checkpoint Primitive

Score a marketer's progress along the maturity model, recommend their next workflow, and aggregate cross-cohort patterns.

> **Lean-scope note:** Per [DESIGN.md Decision 6](../DESIGN.md), this primitive ships scoped to the worked example. The cohort-pattern aggregation operates on a sample cohort included in `examples/cohort-patterns-source.yaml`. Generalizing to a live cohort registry is documented future work — see "What this primitive does not do" at the end of this file.

## Input Contract

| Parameter | Type | Required | Description |
|-----------|------|----------|-------------|
| `marketer` | string | yes | The marketer's name or stable identifier (matches the directory name under `workflows/` and `generated-skills/`) |
| `workflows_dir` | string | no (default: `workflows/{marketer}/`) | Where to find the marketer's captured workflows |
| `generated_skills_dir` | string | no (default: `generated-skills/{marketer}/`) | Where to find the marketer's generated skills |
| `checkpoints_dir` | string | no (default: `checkpoints/`) | Where prior checkpoints live |
| `cohort_source` | string | no (default: `examples/cohort-patterns-source.yaml`) | Sample cohort used for cohort-pattern aggregation in the lean implementation |

## Output Contract: MaturityReport

**Produces:**
- `MaturityReport` — a markdown checkpoint at `checkpoints/{date}/{marketer}.md`
- An updated `cohort-patterns.md` at the repo root summarizing patterns across the cohort

**Consumed by:**
- The top-level orchestrator (which uses the marketer's current tier as the `tier` input to the scaffold primitive on the next Day-1 loop)
- The coach (who reads the report to decide the next intervention)

### MaturityReport sections (every checkpoint must include all)

1. **Header** — marketer, date, current tier
2. **Tier signals** — counts of workflows captured, skills generated, skills used (self-report), days since last run, self-modifications detected
3. **Tier rationale** — which thresholds the marketer met, which they didn't, why this tier and not the next
4. **Tier history** — running table of all prior checkpoints
5. **Recommended next workflow** — name + a one-paragraph justification grounded in the marketer's most recent seam analysis
6. **Recommended next coach action** — what the coach should do next, including a fallback if the marketer's signals diverge from expectation
7. **Tier transition signals to watch for** — concrete observable signals that would indicate readiness for the next tier

## Maturity tier scoring rules

A marketer is at the highest tier whose thresholds are all met. Evaluate from `self-sufficiency` downward; pick the first tier whose every threshold is satisfied.

| Tier | Thresholds (all required) |
|------|---------------------------|
| `self-sufficiency` | All `full-transformation` thresholds met, **AND** the marketer has authored at least one workflow capture for *another* marketer (peer-mentor signal — detected by checking if any `workflows/{other-marketer}/*.yaml` lists this marketer in a `captured_by:` field, future v2) |
| `full-transformation` | 4+ skills generated, **AND** 1+ skill has been self-modified by the marketer (file mtime newer than the parent directory's creation time by 24+ hours, OR coach-flagged in checkpoint history), **AND** AI-mediated work is the marketer's default mode (self-report check from coach) |
| `regular-integration` | 2+ workflows captured, **AND** (2+ skills generated OR 1 skill that addresses 2+ seams), **AND** 5+ total skill runs (self-report or future runtime log) |
| `first-win` | 1+ workflows captured, 1+ skills generated, 0+ skill runs |
| `awareness` | 0 workflows captured, 0 skills generated (default starting state) |

Rationale for each threshold lives in [DESIGN.md](../DESIGN.md). The thresholds are deliberately *artifact-counted* not *outcome-measured* — outcomes (better launches, more pipeline) are downstream of the artifacts and are measured by the marketing team's existing dashboards, not by this primitive.

## Instructions

### Step 1: Validate input

Verify `marketer` is provided and is a valid directory-name (lowercase, no spaces). If `workflows_dir` or `generated_skills_dir` do not exist, that is fine — they may not exist yet for an `awareness`-tier marketer. Treat missing directories as 0 artifacts, not as errors.

### Step 2: Count artifacts

For the marketer:

- **Workflows captured:** count `*.yaml` files directly under `workflows/{marketer}/`. Validate each one against the WorkflowCapture contract using `scripts/validate-workflow.py`. Skip and warn on any that fail validation; do not silently include malformed captures in the count.
- **Skills generated:** count subdirectories under `generated-skills/{marketer}/` that contain a valid `SKILL.md`. Validate each `SKILL.md` against the GeneratedSkill contract using `scripts/validate-skill.py`. Skip and warn on any that fail.
- **Seams addressed across all skills:** sum the number of distinct seam IDs each generated skill addresses. (For lean v1: read each generated skill's directory layout — presence of `skills/{seam}.md` files indicates `full-transformation` tier and counts as 3 seams; presence of a `voice-examples/` directory indicates `regular-integration` and counts as 2 seams; bare `SKILL.md` only counts as 1 seam.)
- **Skill runs:** in lean v1, this is *not* tracked from runtime telemetry. Read it from the prior checkpoint's `Tier signals → Skills used (self-report)` field. If no prior checkpoint, ask the marketer: "How many times have you run any of these skills since the last checkpoint? (Best estimate is fine — round to nearest 5.)" Default to 0 if the marketer is not present and no prior checkpoint exists.
- **Self-modifications:** for each generated skill, compare the `SKILL.md` file's mtime to its parent directory's mtime. If the file mtime is at least 24 hours newer, count that skill as self-modified. (This is a lean heuristic — a future version will use git history.)

### Step 3: Apply the scoring rules

Walk the tier table from `self-sufficiency` down to `awareness`. Pick the first tier whose every threshold is met. Record the chosen tier and which thresholds were satisfied vs. unsatisfied — this drives the "Tier rationale" section of the report.

### Step 4: Read prior checkpoints for tier history

Look in `checkpoints/` for any prior `*.md` files matching this marketer (typically `checkpoints/{date}/{marketer}.md`). Read each one's header to extract `(date, tier)` pairs. Build a running history.

If this is the marketer's first checkpoint, the history is just the row for today.

### Step 5: Recommend the next workflow

Read the marketer's most recently captured workflow (highest `captured_at` date). Look at its `three_seams` list. Apply this rule:

- **If at `awareness`:** there is no captured workflow yet. Recommend the marketer's *easiest* recurring workflow — usually the one they describe with the phrase "and then I do X every week." Coach prompt: "What's the most repetitive thing you do every week?"
- **If at `first-win`:** recommend a workflow that *shares the highest-leverage seam* with the most recent capture. This begins the cross-skill reuse pattern that defines `regular-integration`. (Maya's launch-announcement flagged `repeated_input_collection` on customer-quote pulling → recommend `weekly-customer-quote-roundup` next.)
- **If at `regular-integration`:** recommend the marketer's *highest-volume* not-yet-automated workflow. Volume matters more than seam similarity at this tier — they need cumulative time savings to keep momentum.
- **If at `full-transformation`:** recommend a workflow *outside their normal cadence* — an ad-hoc or interruption-driven workflow. These are the ones that block self-sufficiency-tier readiness because the marketer perceives them as "too unstructured to automate."
- **If at `self-sufficiency`:** there is no recommended workflow for the marketer. Instead, recommend a *peer-mentor pairing* — the marketer should pair with a `first-win` or `awareness`-tier colleague.

Justify the recommendation in one paragraph that names the source seam (or, for `awareness` tier, the source heuristic).

### Step 6: Aggregate cohort patterns

Read `cohort_source` (default `examples/cohort-patterns-source.yaml`). For each marketer in the cohort, walk the same scoring logic from Steps 2–3 against the cohort entry's listed artifacts. (In the lean implementation, the cohort YAML lists each marketer's tier directly — no per-marketer artifact discovery. v2 will discover artifacts from a live `marketers/` directory.)

Identify these patterns and write them to `cohort-patterns.md` at the repo root:

- **Tier distribution:** how many marketers at each tier
- **Repeating seams:** which seam IDs appear in 2+ marketers' captured workflows; flag the top 1-3 as candidates for shared sub-skill extraction
- **Workflow gaps:** which expected workflow types (recurring deliverable, ad-hoc executive request, periodic review, etc.) are *not yet* captured by any marketer
- **Peer-mentor pairings:** for each `awareness` or `first-win` marketer, name a `regular-integration` or higher marketer with the most similar workflow shape

Each pattern is one section in the cohort-patterns document, with a one-line "Action" suggesting what the coach does with the pattern.

### Step 7: Write the checkpoint and update the cohort doc

Write the marketer's checkpoint to `checkpoints/{YYYY-MM-DD}/{marketer}.md`. If the directory does not exist, create it.

Overwrite `cohort-patterns.md` at the repo root with the freshly aggregated patterns.

### Step 8: Print summary

Present this 4-line summary:

```
**Maturity Checkpoint Complete — {marketer}**
- **Tier:** {current_tier} (was: {prior_tier_or_"new"})
- **Recommended next workflow:** {workflow_name}
- **Saved to:** checkpoints/{date}/{marketer}.md
- **Cohort patterns updated:** cohort-patterns.md ({N} patterns surfaced)
```

If the tier changed since the prior checkpoint, name it explicitly: "**Tier change:** first-win → regular-integration."

## What this primitive does *not* do

This is a deliberately lean implementation. It does NOT:

- **Track skill runs from runtime telemetry.** v1 relies on marketer self-report or coach-entered counts. v2 will write a structured log line from each generated skill on every run, which the checkpoint primitive will aggregate.
- **Detect skill self-modification from git history.** v1 uses file mtime as a proxy. v2 will compare git-blamed authorship of the SKILL.md to identify marketer-authored changes specifically.
- **Aggregate from a live cohort.** v1 reads a sample cohort YAML (`examples/cohort-patterns-source.yaml`) so the aggregation logic is demonstrable end-to-end. v2 will iterate over a live `marketers/` directory or a Linear-backed marketer registry.
- **Push notifications.** The coach reads the report; the primitive does not message the marketer or post to Slack.
- **Enforce tier transitions.** If a marketer's metrics meet `regular-integration` thresholds but the coach knows they hit a motivational wall, the coach overrides the tier on the next scaffold call. Primitive 3 reports; the coach decides.
- **Score business outcomes.** Tiers are artifact-counted, not outcome-measured. Pipeline impact, launch quality, content velocity — those are measured by existing marketing dashboards, not by this primitive.
- **Validate the recommended next workflow against the marketer's calendar.** A coach checking "is Maya about to take 2 weeks of PTO?" is a human judgment, not a primitive concern.

The honesty is itself the FDE signal — see [DESIGN.md Decision 7](../DESIGN.md).
