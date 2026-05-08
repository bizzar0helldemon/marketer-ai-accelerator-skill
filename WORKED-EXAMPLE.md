# Worked Example — Maya's Day-1 Loop

This is the reviewer's reading guide. It walks the full Day-1 loop the skill performs, file-by-file, using a single fictional marketer (Maya, Product Marketing) as the demo subject. Every artifact referenced below is committed to this repo — you can open each file and read it in sequence.

If you only have 5 minutes, read this file. It links to everything else in the order that demonstrates the pipeline.

---

## The premise

Maya has been on Product Marketing for ~6 months. Every Friday she drafts a 400-word launch announcement: gather PR notes from Notion, customer quotes from a Salesforce CSV, and the product spec from `#launches` in Slack, then write a draft and email it to `launch-comms@` for VP Marketing review.

That's a real workflow. It also happens to fire on multiple seams the JD names: repeated-input collection (Salesforce export every week), judgment-light formatting (fixed 4-section template), multi-tool context-switching (5 tools to draft 400 words).

The Day-1 loop turns Maya's free-text description into a captured workflow, a working Claude Code skill she can run, and a maturity-model checkpoint that tells the coach what to do next.

---

## Step 1 — Capture the workflow

**Primitive:** [skills/workflow-capture.md](skills/workflow-capture.md)
**Output:** [examples/maya/launch-announcement.yaml](examples/maya/launch-announcement.yaml)

The capture primitive ran a structured conversation with Maya: trigger, inputs, tools, pain points, output, reviewer. Then it applied the three-seam heuristic — repeated-input collection (Salesforce CSV), judgment-light formatting (4-section template), multi-tool context-switching (5 tools).

Open the YAML. Two seams scored `high` and one scored `medium`. Two `high` scores → flagged as a high-priority workflow.

The YAML conforms to the `WorkflowCapture` contract enforced by `scripts/validate-workflow.py` — open the validator if you want to see what every captured workflow must include.

---

## Step 2 — Scaffold the first-win skill

**Primitive:** [skills/skill-scaffold.md](skills/skill-scaffold.md)
**Input:** Maya's `launch-announcement.yaml` from Step 1
**Tier passed:** `first-win`
**Output:** [examples/maya/generated-skill/SKILL.md](examples/maya/generated-skill/SKILL.md)

The scaffold primitive picked the *primary seam* — for `first-win` tier, the rule is "highest leverage, most isolated." Two seams tied at `high` (`repeated_input_collection` and `multi_tool_context_switching`); the tie-break favors the seam with the smallest integration surface, so `repeated_input_collection` won.

Then it generated a SKILL.md tailored to the tier:

- **Single-paste input** — Maya doesn't structure or label what she pastes
- **Fixed 4-section template** (hook / what shipped / customer voice / what's next, ~400 words)
- **Specific voice rules** lifted from the coach voice guide, plus rules pulled from Maya's pain points
- **No-invented-quotes placeholder** — if the paste lacks a customer quote, the skill writes a literal `[CUSTOMER QUOTE NEEDED — pull from Salesforce report 'Launch Quotes Q2 2026']` instead of fabricating one
- **A closing section** that names what `regular-integration`-tier scaffolding would add — the maturity-progression hook visible inside the generated skill itself

The SKILL.md is a real, runnable Claude Code skill. It validates against `scripts/validate-skill.py`. A reviewer can clone the repo and install it.

---

## Step 3 — Checkpoint Maya's maturity

**Primitive:** [skills/maturity-checkpoint.md](skills/maturity-checkpoint.md)
**Inputs:** Maya's directory of captured workflows + generated skills
**Output (per-marketer):** [examples/maya/checkpoint.md](examples/maya/checkpoint.md)
**Output (cohort-level):** [examples/cohort-patterns.md](examples/cohort-patterns.md)

The checkpoint primitive walked the tier scoring rules from `self-sufficiency` down to `awareness`. Maya meets `first-win` thresholds (1+ workflow ✓, 1+ skill ✓, 0+ runs ✓) but does not meet `regular-integration` (needs 2+ workflows, has 1).

**Tier: `first-win`.**

It then applied the tier-specific next-workflow rule: "for `first-win`, recommend a workflow that shares the highest-leverage seam with the most recent capture." Maya's `repeated_input_collection` was Salesforce quote pulling, so the recommendation is `weekly-customer-quote-roundup`. Capturing that workflow next will produce a skill that can share the quote-pulling logic with the launch-announcement skill — the cross-skill reuse pattern that defines `regular-integration` tier.

The report includes a *fallback* rule for signal divergence: if Maya doesn't run her first skill in 2 weeks, the friction is in *gathering*, not drafting, and the next workflow to capture is the gathering one regardless of cohort patterns. **The primitive proposes; the coach decides.**

---

## Step 4 — Aggregate cohort patterns

**Same primitive (Step 6 of its own procedure).**
**Input:** [examples/cohort-patterns-source.yaml](examples/cohort-patterns-source.yaml) — sample cohort of 5 fictional marketers
**Output:** [examples/cohort-patterns.md](examples/cohort-patterns.md)

The cohort source fixture lists 5 marketers across all maturity tiers (Devon at awareness, Maya at first-win, Sam and Riley at regular-integration, Jordan at full-transformation). The aggregation surfaces:

- **Tier distribution** — healthy 1/1/2/1/0 shape for an 8-week-old cohort
- **Repeating seams** — `repeated_input_collection` appears in 4 of 5 captured workflows. Customer-quote pulling specifically is the top shared sub-skill extraction candidate (Maya, Sam, Riley all flagged it).
- **Workflow gaps** — *zero* marketers have captured an ad-hoc executive request workflow. That gap is named explicitly with a coach action: "plant the seed at the next checkpoint cycle."
- **Peer-mentor pairings** — explicitly chosen for shape-similarity, not just tier-gap. Jordan pairs with Devon (largest tier gap, peer-demo of self-sufficiency); Sam pairs with Maya (similar weekly-content-piece shape, one tier ahead — exactly the right gap for "show, don't lecture").

This is the JD's "recognize patterns across the cohort and scale reusable solutions" ask, encoded as a primitive.

---

## How the JD maps to the artifacts

Read this table left-to-right. Every JD ask has a corresponding artifact a reviewer can open.

| JD ask | Primitive | Artifact you can read |
|---|---|---|
| "Identify and document high-leverage workflow transformations within marketing teams" | Workflow Capture (Primitive 1) | [examples/maya/launch-announcement.yaml](examples/maya/launch-announcement.yaml) |
| "Build custom tools, agents, automations, and skills for individual marketers" | Skill Scaffold (Primitive 2) | [examples/maya/generated-skill/SKILL.md](examples/maya/generated-skill/SKILL.md) |
| "Track each marketer's progress along a maturity model" | Maturity Checkpoint (Primitive 3, marketer view) | [examples/maya/checkpoint.md](examples/maya/checkpoint.md) |
| "Recognize patterns across the cohort and scale reusable solutions" | Maturity Checkpoint (Primitive 3, cohort view) | [examples/cohort-patterns.md](examples/cohort-patterns.md) |
| "Action bias — show working POC over polished deck" | The whole repo | This file. Run `bash scripts/verify.sh` to confirm 22/22 conformance. |

---

## What the loop does *not* do — read this before judging the artifact

The skill is honest about its scope. Each primitive's "what this does not do" section names the constraint:

- **No live integrations.** The capture primitive is a structured conversation, not a Slack/Notion/Salesforce client. The 30/60/90 plan in the cover letter names how that gap closes in Month 2.
- **No runtime telemetry.** The maturity primitive does not yet track skill *runs* automatically — it relies on marketer self-report or coach-entered counts. v2 will write a structured log line from each generated skill.
- **No live cohort registry.** The cohort aggregation reads a sample fixture for the demo. v2 will discover marketers from a live registry. This is [DESIGN.md Decision 6](DESIGN.md#decision-6-worked-example-over-generic-templates) — lean Primitive 3 by intention.
- **No business-outcome scoring.** The maturity model is artifact-counted, not outcome-measured. Pipeline lift, launch quality, content velocity — those are downstream and owned by existing dashboards.

The honesty is the FDE signal — see [DESIGN.md Decision 7](DESIGN.md#decision-7-honesty-about-scope-over-implication-of-scale).

---

## Run it yourself

```bash
git clone https://github.com/bizzar0helldemon/marketer-ai-accelerator-skill.git
cd marketer-ai-accelerator-skill
bash scripts/verify.sh
```

You should see `Pass: 22   Fail: 0`. Then add the directory to a Claude Code session:

```bash
claude --add-dir .
```

And try the Day-1 loop on a marketer of your own. The skill will do exactly what it did for Maya — capture, scaffold, checkpoint — but with whatever workflow you describe.
