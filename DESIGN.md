# Architecture Decisions

This documents WHY the Marketer AI Accelerator skill is structured the way it is. For what it does and how to use it, see [README.md](README.md).

## Data Flow Across Boundaries

```
workflow-capture.md      skill-scaffold.md         maturity-checkpoint.md
Produces:                Consumes/Produces:        Consumes:
WorkflowCapture     -->  GeneratedSkill       -->  MaturityReport
                                                    + CohortPatternDelta

WorkflowCapture          GeneratedSkill            MaturityReport
  marketer          -->    marketer            -->   marketer
  workflow_name     -->    source_workflow     -->   workflows_captured (count)
  trigger                  tier                -->   skills_generated (count)
  inputs            -->    skill_name                tier_history
  tools_touched     -->    affordances               current_tier
  pain_points       -->    voice_examples            recommended_next_workflow
  output                   templates           -->   peer_mentor_pairing (if self-sufficient)
  reviewer
  three_seams       -->    primary_seam_addressed
```

Each primitive's full contract is defined in its own file (`skills/*.md`). This view shows how fields align across boundaries.

## Decisions

### Decision 1: Composable Primitives Over Monolithic Skill

**Context:** A "marketer accelerator" could be a single large skill that takes a marketer's name and runs everything. That is simpler to author but harder to reuse, test in isolation, or extend without side effects.
**Decision:** Three reference-file primitives (capture, scaffold, checkpoint) orchestrated by a thin SKILL.md that supports both the full Day-1 loop and direct invocation of any single primitive.
**Rationale:** Each primitive has a single responsibility and a defined contract. A workflow captured by an external intake form (Notion template, Slack bot) can flow into the scaffold primitive without any change. A checkpoint can run on workflows that never went through the capture primitive — the same pattern that worked for the TLDR Demo Skill.
**Consequences:** Adding a new mode (e.g., "audit a workflow without scaffolding") is a new orchestrator, not a new skill. Tradeoff: readers must open multiple files to understand the full pipeline. The contract view above and SKILL.md's step-by-step structure mitigate this.

### Decision 2: Reference Files Over Subagent Spawning

**Context:** Claude can execute multi-step workflows by spawning subagents or by referencing instruction files that the main agent follows sequentially. Subagents offer parallelism but add execution complexity.
**Decision:** Reference files. SKILL.md points to each primitive with `[skills/workflow-capture.md](skills/workflow-capture.md)` and the agent follows instructions inline.
**Rationale:** Simpler execution model with predictable, deterministic behavior. A non-engineer marketer can open any primitive file and read it as plain English instructions — no runtime abstractions to understand. This matters specifically for the JD's "self-sufficiency" tier: the marketer should be able to read the skill that was generated for them and modify it.
**Consequences:** No parallel execution across primitives, but the primitives are sequential anyway (capture → scaffold → checkpoint). Tradeoff is acceptable.

### Decision 3: Structured Contracts Between Primitives

**Context:** Primitives could pass unstructured text or structured data with named types. Unstructured handoffs are flexible but fragile.
**Decision:** Named types (`WorkflowCapture`, `GeneratedSkill`, `MaturityReport`) with required/optional field markers defined in each primitive's input and output contracts.
**Rationale:** Contracts make primitives pluggable. Any producer matching the `WorkflowCapture` contract feeds the scaffold primitive — it does not have to be this project's capture primitive. A marketing ops team that already has a workflow-intake Notion template can target the same YAML schema and skip Primitive 1 entirely.
**Consequences:** Adding a field requires updating contracts in both producer and consumer. Deliberate friction — forces consideration of cross-boundary impact.

### Decision 4: YAML for Workflow Capture, Markdown for Everything Else

**Context:** Workflow captures are structured (fields with constrained shapes). Skill outputs and maturity reports are narrative documents.
**Decision:** YAML for the workflow capture format (Primitive 1's output, Primitive 2's input). Markdown for everything else.
**Rationale:** YAML is readable by both humans and downstream skills without parsing logic. A marketer can open `workflow.yaml`, edit the pain-points field directly, and re-run scaffold. Markdown is the right format for the skill outputs — they ship to a marketer's editor, not a database.
**Consequences:** Two formats in the repo. The contract view above documents which boundary uses which format.

### Decision 5: Maturity Tier as a Parameter, Not a Detection

**Context:** Primitive 2 could try to *detect* the right maturity tier for a marketer (by reading their checkpoint history) or could *accept* the tier as an explicit parameter from the orchestrator.
**Decision:** Explicit parameter. The orchestrator (or the user) passes a tier; the scaffold primitive trusts it and generates accordingly.
**Rationale:** Detection couples Primitive 2 to Primitive 3's outputs, breaking composability. An external system (or a coach who knows the marketer) should be able to invoke scaffold with a tier directly. Explicit is debuggable; auto-detection hides judgment behind opaque scoring.
**Consequences:** The orchestrator (when running the full Day-1 loop) calls Primitive 3 first to get the marketer's current tier, *then* calls Primitive 2 with that tier. The full loop reads as: checkpoint → capture → scaffold-at-current-tier → updated-checkpoint.

### Decision 6: Worked Example Over Generic Templates

**Context:** Primitive 3 could be built generic (works on any marketer with any workflow set) or scoped to the worked example for the application demo.
**Decision:** Lean Primitive 3 — works on the worked-example marketer (Maya) end-to-end; the cohort-pattern aggregation works on a hard-coded sample cohort. Generalization is flagged as future work.
**Rationale:** A reviewer cloning the repo wants to see the whole pipeline run, not a generic checkpoint engine that requires real cohort data to be useful. Lean scoping for Primitive 3 keeps the build inside the application timeline without compromising the composability story — the contract is generic, the implementation is scoped.
**Consequences:** Primitive 3 is honest about its scope inside the SKILL.md ("works on the included worked example end-to-end; cohort-pattern aggregation operates on a sample cohort included in `examples/cohort-patterns-source.yaml`"). The honesty itself is a signal — see Decision 7.

### Decision 7: Honesty About Scope Over Implication of Scale

**Context:** A skill built for a job application can imply more capability than it has by hiding limits behind plausible interfaces.
**Decision:** Every primitive's SKILL.md states what it currently does and what it does not. The cohort-pattern primitive specifically names that it operates on a sample cohort, not a real one.
**Rationale:** The JD values action bias and working POCs. A skill that demos cleanly on the worked example but is honest about its current scope demonstrates more judgment than a skill that papers over limits. The same discipline applies to ownership claims — every artifact in this repo is authored by Stephen, with no third-party tools claimed as authored work.
**Consequences:** Reviewers reading the skill files will see explicit "what this does not do yet" notes. This is intentional — it signals the practitioner ships honestly.

## Why This Architecture Fits Stripe

| Decision | Hiring need | Evidence |
|----------|-------------|----------|
| Composable primitives | "Recognize patterns across the cohort and scale reusable solutions" | The same scaffold primitive serves first-win, regular-integration, and full-transformation tiers — pattern reuse is built into the primitive contract |
| Reference files | "Teach marketers to build and iterate on their own tools independently" | Generated skills are plain markdown the marketer can open, read, and modify — no runtime abstractions, no opaque framework |
| Structured contracts | "Embed and identify high-leverage transformations" | A marketer's workflow becomes structured data the moment Primitive 1 runs — the seam analysis is data-driven, not vibes-driven |
| YAML + Markdown only | "20-marketer cohort, no dedicated engineers" | Zero dependencies. A marketer can edit their workflow.yaml in any editor and re-run scaffold |
| Tier-as-parameter | "Maturity model: awareness → first win → regular integration → full transformation → self-sufficiency" | The maturity model is encoded in the scaffold primitive's tier branches — not implicit in the marketer's interaction |
| Lean Primitive 3 | "Action bias — show working POC over polished deck" | The worked example runs end-to-end. The lean cohort scope is documented honestly. |
| Honesty about scope | "Forward Deployed Engineer judgment" | Every primitive states what it does not do yet. Reviewers see judgment, not a sales deck. |

## What this skill does *not* do (yet)

- It does not connect to live marketing systems (Marketo, Salesforce, HubSpot). The capture primitive is a structured-conversation tool — the integration layer is future work. Owning that gap is the strategy: a marketer pasting structured data is more reliable than a fragile API integration on Day 1, and the integration layer can be added per-team based on which systems each marketing org actually uses.
- The cohort-pattern aggregation operates on a sample cohort included in `examples/`. Generalizing it to a live cohort requires a `marketers.yaml` registry and a checkpoint-history index — straightforward, just out of scope for the application timeline.
- Generated skills are starting points, not finished products. The marketer is expected to iterate on them — that *is* the maturity-model progression. A skill that ships pre-perfected would skip the regular-integration → full-transformation tier transition.
