---
name: marketer-ai-accelerator
description: >
  Embeds with a marketer to identify high-leverage workflow transformations,
  generate custom Claude Code skills for them, and track their progression
  along an awareness → first win → regular integration → full transformation →
  self-sufficiency maturity model. Use when asked to embed with a marketer,
  capture a marketing workflow, scaffold a skill for a marketer, check a
  marketer's maturity progress, or find patterns across a marketer cohort.
  Accepts a marketer name (required) and either a workflow description (for
  capture) or an existing workflow.yaml (for scaffold) or a marketer ID (for
  checkpoint).
allowed-tools: Read, Write, Bash
---

# Marketer AI Accelerator Pipeline

Parse the user's request to determine which mode to run:

- **Capture mode:** the user describes a marketer and a workflow they do manually
- **Scaffold mode:** the user has a captured `workflow.yaml` and wants a Claude Code skill generated for it
- **Checkpoint mode:** the user names a marketer and wants their maturity-model progress assessed
- **Full Day-1 loop:** the user wants all three primitives run end-to-end on a new workflow

If the marketer name is missing, ask for it before proceeding. If the mode is ambiguous, ask the user to clarify.

## Step 1: Capture (Workflow Intake)

Required when the input is a free-text workflow description rather than a structured `workflow.yaml`.

Ask the marketer (or accept from input) targeted discovery questions:
1. What triggers this workflow?
2. What inputs do you gather, and from where?
3. What tools do you touch in sequence?
4. Where does time get lost?
5. What is the final output, and who reviews it?

Capture the answers into a structured `workflow.yaml` document. Then identify the three highest-leverage automation seams using the fixed heuristic (repeated-input collection, judgment-light formatting, multi-tool context-switching).

Pass the captured `workflow.yaml` and the marketer's name to Step 2.

Full instructions: [skills/workflow-capture.md](skills/workflow-capture.md)

## Step 2: Scaffold (Skill Generation)

Required when the user wants a Claude Code skill generated for a captured workflow.

Read the `workflow.yaml` and a target maturity tier (`first-win`, `regular-integration`, or `full-transformation`). Generate a Claude Code Skill — `SKILL.md` plus any supporting prompts — tailored to the captured workflow at the target tier.

- **First-win tier:** simple, single-shot prompts. The marketer pastes context and gets a draft.
- **Regular-integration tier:** input templates, output formatting, and capture of the marketer's voice from past examples.
- **Full-transformation tier:** multi-primitive skill the marketer can iterate on themselves, with explicit affordance points marked in the SKILL.md.

Pass the generated skill path and marketer name to Step 3.

Full instructions: [skills/skill-scaffold.md](skills/skill-scaffold.md)

## Step 3: Checkpoint (Maturity-Model Progression)

Run after a new skill ships, or on any periodic cadence.

Scan the marketer's `workflows/` and `generated-skills/` directories. Compare against the marketer's prior checkpoints in `checkpoints/`. Score progress along the maturity model: *awareness → first win → regular integration → full transformation → self-sufficiency*.

Identify which workflow to focus on next based on the marketer's current tier:
- First-win marketers need their *easiest* workflow tackled first
- Regular-integration marketers need their *most repeated* workflow targeted
- Transformation-tier marketers need their *highest-volume* workflow targeted
- Self-sufficiency-tier marketers need to be paired with newer marketers as peer mentors

Surface patterns across the cohort: which workflow types repeat, which skill scaffolds get reused, which marketers are ready to mentor.

Full instructions: [skills/maturity-checkpoint.md](skills/maturity-checkpoint.md)

## Output

### Capture mode

Write the captured workflow to `workflows/{marketer}/{workflow-name}.yaml`.

### Scaffold mode

Write the generated skill to `generated-skills/{marketer}/{skill-name}/SKILL.md` plus any supporting files.

### Checkpoint mode

Write the marketer's checkpoint to `checkpoints/{date}/{marketer}.md`. Update `cohort-patterns.md` at the repo root with any new cross-cohort patterns observed.

### Full Day-1 loop

Run all three steps in sequence. Produce all three outputs above. Present a summary to the user:

```
**Day-1 Loop Complete for {marketer}**
- **Workflow captured:** workflows/{marketer}/{workflow-name}.yaml
- **Skill generated (tier: {tier}):** generated-skills/{marketer}/{skill-name}/SKILL.md
- **Maturity checkpoint:** checkpoints/{date}/{marketer}.md ({current-tier})
- **Recommended next workflow:** {workflow-name}
```

## Composability — invoke any primitive directly

Each of the three primitives is independently invokable. To use only Primitive 1, ask: "Capture Maya's launch-announcement workflow." To use only Primitive 2, ask: "Scaffold a first-win skill from this workflow.yaml." To use only Primitive 3, ask: "Check Maya's maturity progress."

Composability is a deliberate signal: this is a system, not a monolith. The same pattern that ships TLDR newsletters ships marketer accelerations.
