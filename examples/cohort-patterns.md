# Cohort Patterns — Marketer AI Accelerator
**Updated:** 2026-05-07
**Cohort size:** 5 marketers
**Source:** [examples/cohort-patterns-source.yaml](cohort-patterns-source.yaml)

> Aggregated by `skills/maturity-checkpoint.md` Step 6. Lean v1 reads the sample
> cohort fixture at `cohort-patterns-source.yaml`. v2 will discover marketers
> from a live registry. See [DESIGN.md Decision 6](../DESIGN.md) for the
> lean-scope rationale and "What this primitive does not do" in
> [skills/maturity-checkpoint.md](../skills/maturity-checkpoint.md) for the
> generalization roadmap.

## Tier distribution

| Tier | Count | Marketers |
|------|-------|-----------|
| `awareness` | 1 | Devon (Content Marketing) |
| `first-win` | 1 | Maya (Product Marketing) |
| `regular-integration` | 2 | Sam (Growth), Riley (Brand) |
| `full-transformation` | 1 | Jordan (Lifecycle) |
| `self-sufficiency` | 0 | — |

The shape (1 / 1 / 2 / 1 / 0) is healthy for a cohort 8 weeks into the embed: the bulk of marketers have crossed `first-win` and are building cumulative time savings; one marketer is at `full-transformation` and is the natural peer-mentor anchor; one is still pre-onboarding (Devon).

## Repeating seams

Seam IDs that appear in 2+ marketers' captured workflows. The top candidate is the highest-priority shared sub-skill extraction target for the next regular-integration scaffolding pass.

| Seam | Appears in | Marketers |
|------|------------|-----------|
| `repeated_input_collection` | **4 of 5 marketers** | Maya, Sam, Riley, Jordan |
| `judgment_light_formatting` | 3 of 5 marketers | Sam, Riley, Jordan |
| `multi_tool_context_switching` | 2 of 5 marketers | Sam, Jordan |

**Top shared-extraction candidate:** Customer-quote pulling.

Maya, Sam, and Riley have all flagged Salesforce-quote-pulling as the high-leverage instance of `repeated_input_collection`. (Jordan's drip-campaign-personalization is in the same seam family but operates on different content, so the extracted sub-skill would not directly serve her.)

**Action:** Extract a `customer-quote-pull` sub-skill at the next regular-integration scaffolding session for any of {Maya, Sam, Riley}. Reuse the same sub-skill across all three marketers' skill directories — the cross-marketer reuse is itself a self-sufficiency signal for whoever maintains the shared sub-skill.

## Workflow gaps

Workflow types that are *not yet* captured by any marketer in the cohort. These are typically high-pain (because they interrupt) but perceived as "too unstructured to automate" — exactly the misperception the embed should correct.

| Gap | Captured by | Action |
|-----|-------------|--------|
| Ad-hoc executive request (CMO ask, board prep) | 0 / 5 | Plant the seed at next checkpoint cycle. Frame as: "Even unstructured asks have a structure — capture the *most recent* one and the structure becomes visible." |
| Press inquiry response | 0 / 5 | Lower priority unless Comms partners flag a problem. |
| Periodic competitive-positioning review | 0 / 5 | Likely a Sam (Growth) workflow once she's at full-transformation. Plant for next cycle. |

## Peer-mentor pairings

Pairings recommended by the maturity-checkpoint primitive based on tier gap and workflow-shape similarity.

| Mentor | Mentee | Reason |
|--------|--------|--------|
| **Jordan (full-transformation)** | **Devon (awareness)** | Largest tier gap pairs with the marketer who most needs context. Jordan can run Devon's first capture session as a peer demo — Devon sees what self-sufficiency looks like before he scaffolds his first skill. |
| **Sam (regular-integration)** | **Maya (first-win)** | Similar workflow shape (weekly content piece). Sam is one tier ahead — exactly the right gap for "show, don't lecture." Sam can demo what a regular-integration-tier skill feels like in practice. |
| **Riley (regular-integration)** | **Maya (first-win)** | Riley's voice anchors are the strongest in the cohort. When Maya graduates to regular-integration tier and inlines voice anchors for the first time, Riley should walk her through the methodology. |

Note: Jordan is *not* recommended as Maya's mentor despite the tier gap. The shape mismatch (lifecycle email vs. launch announcements) means the demos would not transfer cleanly. Smaller tier gap + shared shape > larger tier gap + shape mismatch.

## What this skill is *not* yet doing

This is a deliberately lean cohort aggregation. It does NOT yet:

- **Detect seam-overlap automatically.** The customer-quote-pulling extraction candidate above was identified by reading the cohort YAML; v2 will pattern-match across captured `WorkflowCapture` documents.
- **Track skill *runs* across the cohort.** Tier scoring and pattern detection use captured workflows and generated skills as proxies. v2 will read a runtime log written by each generated skill on every run.
- **Surface adoption laggards.** A marketer who captures workflows but never runs the resulting skills is invisible to v1. v2 will flag the divergence.
- **Measure cohort outcomes.** Pipeline lift, launch quality, content velocity — those are downstream measurements owned by the marketing team's existing dashboards. The maturity model tracks *artifact* progression, not *outcome* progression. They correlate over time but are not the same.
