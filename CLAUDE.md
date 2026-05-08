# Marketer AI Accelerator Skill — Resumption Context

**For:** Stephen Harrow + any Claude session that picks this up
**Purpose:** Working portfolio artifact for the Stripe Forward Deployed AI Accelerator (Marketing) application
**Job posting:** https://stripe.com/jobs/listing/forward-deployed-ai-accelerator-marketing/7747638
**Repo:** `github.com/bizzar0helldemon/marketer-ai-accelerator-skill`
**Status:** All five sessions complete. All three primitives implemented. Worked example for Maya end-to-end.

---

## CRITICAL CONTEXT

This project is a **job application portfolio piece**. It will be submitted alongside a cover letter and resume. **Quality, polish, and demonstration of skill matter more than feature count.** Treat every file as if the hiring manager will read it.

**What this demo needs to prove:**
1. Stephen can design and build modular Claude Skills (SKILL.md architecture) — the same pattern as [TLDR Demo Skill](https://github.com/bizzar0helldemon/tldr-newsletter-briefing-skill)
2. Stephen thinks in composable systems — small pieces that combine into the JD's three core asks
3. Stephen builds for non-technical users (marketers), not just engineers
4. Stephen ships honest, scope-aware work — explicit about what each primitive does *not* do yet
5. Stephen already understands the embedded-AI / maturity-model paradigm the JD describes

---

## Build plan — five sessions

| Session | Output | Status |
|---|---|---|
| 1 | Repo scaffolding, top-level SKILL.md, README.md, DESIGN.md, CLAUDE.md, SETUP.md, primitive stubs, scripts/verify.sh | Done |
| 2 | Primitive 1 (`workflow-capture.md`) — full SKILL.md + tested on Maya / weekly launch announcement + contract validator (`scripts/validate-workflow.py`) + Maya fixture (`examples/maya/launch-announcement.yaml`) | Done |
| 3 | Primitive 2 (`skill-scaffold.md`) — full SKILL.md with all three tier branches + skill validator (`scripts/validate-skill.py`) + Maya first-win skill fixture (`examples/maya/generated-skill/SKILL.md`) | Done |
| 4 | Primitive 3 (`maturity-checkpoint.md`) — lean implementation per Decision 6 + sample cohort fixture (`examples/cohort-patterns-source.yaml`, 5 marketers across all tiers) + Maya checkpoint (`examples/maya/checkpoint.md`, first-win) + cohort patterns delta (`examples/cohort-patterns.md`) | Done |
| 5 | `WORKED-EXAMPLE.md` reviewer's reading guide + README polish + ownership-discipline sweep (clean) + final verify (22/22) + GitHub push | In progress |

**Total estimate:** ~8–11 hours. Compressible to a long weekend.

---

## Files in this repo

| File | Purpose | Status |
|---|---|---|
| `README.md` | Entry point — architecture, quick start, worked example, about | Done |
| `SKILL.md` | Top-level orchestrator — wires three primitives into the Day-1 loop | Done |
| `DESIGN.md` | Architectural decisions + "Why this fits Stripe" + honest scope notes | Done |
| `WORKED-EXAMPLE.md` | Reviewer's reading guide walking Maya's Day-1 loop file-by-file | Done |
| `CLAUDE.md` | This file. Resumption context | Done |
| `SETUP.md` | CLI setup instructions (Desktop is out of scope for v1) | Done |
| `skills/workflow-capture.md` | Primitive 1 — workflow intake | Done |
| `skills/skill-scaffold.md` | Primitive 2 — skill generation, all three tier branches | Done |
| `skills/maturity-checkpoint.md` | Primitive 3 — maturity scoring (lean per Decision 6) | Done |
| `skills/voice.md` | Coaching voice guide (peer-coach, not consultant-jargon) | Done |
| `examples/maya/launch-announcement.yaml` | Maya's captured workflow | Done |
| `examples/maya/generated-skill/SKILL.md` | Maya's first-win skill (real, runnable) | Done |
| `examples/maya/checkpoint.md` | Maya's maturity checkpoint at first-win tier | Done |
| `examples/cohort-patterns-source.yaml` | Sample cohort fixture (5 fictional marketers) | Done |
| `examples/cohort-patterns.md` | Aggregated cohort patterns delta | Done |
| `workflows/`, `generated-skills/`, `checkpoints/` | Output directories at runtime | Empty (gitkeep) |
| `scripts/verify.sh` | Install verification (22/22 structural + contract checks) | Done |
| `scripts/validate-workflow.py` | WorkflowCapture contract validator | Done |
| `scripts/validate-skill.py` | GeneratedSkill contract validator | Done |

---

## Decisions already locked

- **Three primitives, lean Primitive 3.** Primitive 3 works end-to-end on the worked example only; cohort-pattern aggregation operates on a sample cohort. See `DESIGN.md` Decision 6.
- **Reference files over subagents.** Each primitive is a markdown instruction file. See `DESIGN.md` Decision 2.
- **YAML for workflow capture, markdown for everything else.** See `DESIGN.md` Decision 4.
- **Tier is an explicit parameter to scaffold, not auto-detected.** Composability over coupling. See `DESIGN.md` Decision 5.
- **Repo will be pushed at end of Session 5.** No partial pushes — the worked example must run end-to-end first.

---

## Verified ownership policy

This skill is authored by Stephen. It is OK to claim authorship freely.

It does NOT include:
- GIMP MCP, Ableton MCP, PDF Filler — those are third-party integrations Stephen deploys but did not author. Do not reference them as authored work in this repo or any application doc.

The ownership-discipline reminder originated in the prior TLDR application cycle. The lesson: never claim authorship of third-party MCP servers Stephen deploys for clients but did not write.

---

## When in doubt

- **Match the TLDR Demo Skill structure** (https://github.com/bizzar0helldemon/tldr-newsletter-briefing-skill). The frontmatter, contract tables, step-by-step instructions, and DESIGN.md decision format all mirror that repo.
- **Be honest about scope.** Every primitive states what it does and what it does not yet do. The honesty itself is a signal of FDE judgment.
- **Compose, don't couple.** Each primitive must work standalone. The composability test is in `DESIGN.md`.
- **Action bias.** When in doubt between "polish another doc" and "ship the next primitive," ship the next primitive.

---

*Resume from this state by reading SKILL.md → DESIGN.md → WORKED-EXAMPLE.md.*
