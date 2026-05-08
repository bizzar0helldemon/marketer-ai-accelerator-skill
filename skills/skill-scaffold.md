# Skill Scaffold Primitive

Generate a Claude Code skill (a `SKILL.md` plus any supporting prompt files) tailored to a captured workflow at a target maturity tier.

## Input Contract

| Parameter | Type | Required | Description |
|-----------|------|----------|-------------|
| `workflow_yaml_path` | string | yes | Path to a `WorkflowCapture` YAML document produced by Primitive 1 (or any equivalent producer matching the contract) |
| `tier` | string | yes | One of: `first-win`, `regular-integration`, `full-transformation` |
| `voice_examples_path` | string | conditional | Path to a directory containing 2+ past marketer-authored output examples (markdown). **Required for `regular-integration` and `full-transformation` tiers; ignored at `first-win`.** |
| `skill_name` | string | no | Override the default skill name. Defaults to `{marketer}-{workflow_name}-draft` (or `-pipeline` for `full-transformation`). |

## Output Contract: GeneratedSkill

**Produces:** `GeneratedSkill` — a directory containing a valid Claude Code SKILL.md plus optional supporting files
**Consumed by:** [skills/maturity-checkpoint.md](maturity-checkpoint.md) (reads the directory contents to score progress) and the marketer (who installs and runs it)

### Directory layout per tier

```
generated-skills/{marketer}/{skill-name}/      <- root for all tiers
├── SKILL.md                                   <- always present; valid frontmatter required
│
├── voice-examples/                            <- regular-integration & full-transformation only
│   ├── example-1.md
│   └── example-2.md
│
├── templates/                                 <- full-transformation only
│   ├── input-template.md
│   └── output-template.md
│
└── skills/                                    <- full-transformation only
    ├── primitive-1.md                         <- one per addressed seam
    ├── primitive-2.md
    └── primitive-3.md
```

### Required frontmatter on every generated SKILL.md

```yaml
---
name: {skill-name}                  # kebab-case, unique
description: >                       # 2-4 sentences, includes "use when..." trigger
  ...
allowed-tools: Read, Write           # plus any others the workflow needs
---
```

## Tier behavior

| Tier | Seams addressed | Inputs | Voice handling | Affordances |
|------|----------------|--------|----------------|-------------|
| `first-win` | 1 (primary only) | One free-text paste | Coach-voice rules in SKILL.md; no examples | None |
| `regular-integration` | 2 (primary + secondary) | Named input slots | 2-3 inlined voice anchors from examples | Voice examples directory the marketer can edit |
| `full-transformation` | 3 (all seams) | Multi-step, structured | Voice examples + templates the marketer owns | Explicit `# Affordance:` markers throughout, sub-primitives |

## Instructions

### Step 1: Validate the input

Run the WorkflowCapture validator on `workflow_yaml_path`:

```bash
python3 scripts/validate-workflow.py {workflow_yaml_path}
```

If exit code is not 0, stop and surface the validator output to the user. Do not generate a skill from an invalid workflow capture.

If `tier` is `regular-integration` or `full-transformation`, also verify `voice_examples_path` exists and contains at least 2 markdown files. If not, stop and ask the marketer to supply examples first. (For tier 1 first-win, voice examples are not required — proceed without them.)

### Step 2: Pick the primary seam

Read the `three_seams` list from the workflow capture. Apply these tier-specific selection rules.

**For `first-win`:**
- Prefer seams scored `high` over `medium` over `low`
- Among ties, prefer the *most isolated* seam — the one that requires the fewest distinct tools to address. This minimizes integration surface for the first skill.
- Tie-break order: `repeated_input_collection` > `judgment_light_formatting` > `multi_tool_context_switching` (seams earlier in this list have less integration cost when first-tier-automated)

**For `regular-integration`:**
- Pick the highest-leverage seam regardless of isolation (the marketer can handle complexity now)
- Pick a *secondary seam* of medium-or-higher leverage to also address. If only one seam fired, just use the primary.

**For `full-transformation`:**
- Address all fired seams. The skill becomes a multi-primitive pipeline (one sub-primitive per seam).

Record the chosen seam(s) — they drive the generation in Step 3.

### Step 3: Generate the skill — branch on tier

#### Step 3A — `first-win` tier

Goal: the marketer's *first successful AI-assisted output*. Optimize for time-to-first-run, not for polish or composability.

Generate a SKILL.md with this structure:

1. **Frontmatter** with `name: {marketer}-{workflow_name}-draft`, a `description` that names exactly when the marketer should invoke this skill (e.g., "Use when Maya needs to draft a launch announcement and has gathered her sources"), and `allowed-tools` set to the minimum needed (usually `Read, Write`).
2. **Body — single prompt.** The skill accepts one free-text paste from the marketer (no input templates, no field structure). Whatever order the marketer pastes context in, the skill works with it.
3. **Output structure section** describing the fixed format from the workflow's `output.format` field. Use the captured pain points to dictate which structural rules matter — if the marketer flagged "house style" pain, name the structural rules tightly.
4. **Voice rules section** with 4-6 short bullets in coach voice (lift from `skills/voice.md` plus any voice signal in the workflow's pain points).
5. **Output destination** — write to `output/{date}-{workflow-name}.md` in the marketer's working directory. Use today's date (YYYY-MM-DD) at run time.
6. **Summary line** — after writing, the skill prints a 3-line summary (saved-to, word-count, voice-sanity-check).

Do NOT include voice examples, named input slots, sub-primitives, or affordance markers at this tier. The skill is small on purpose.

#### Step 3B — `regular-integration` tier

Goal: the skill becomes part of the marketer's *regular workflow*. Voice and structure get tightened.

Generate a SKILL.md with this structure:

1. **Frontmatter** with `name: {marketer}-{workflow_name}-template`, an updated `description` reflecting that this is the templated version, and `allowed-tools` including `Read` for voice examples.
2. **Input slots** — named fields the marketer fills in (e.g., `Product spec:`, `PR notes:`, `Customer quotes:`). Each slot maps to one of the `inputs[].source` fields in the workflow capture.
3. **Voice anchors** — read 2-3 markdown files from `voice_examples_path`, inline excerpts directly in the SKILL.md under a `## Voice anchors` section. Use the marketer's actual phrasing as the source of truth for tone.
4. **Output structure section** — same 4-section template as first-win, but tightened with marketer-specific structural rules pulled from voice examples (paragraph length, bullet style, etc.).
5. **Secondary seam handling** — add a section addressing the secondary seam. For example, if the secondary seam is `repeated_input_collection`, add a "Smart-paste" section that handles common input formats (CSV columns, Notion URLs) without asking the marketer to pre-format them.
6. **Output destination** — same as first-win.
7. **Iteration note** — at the end of the SKILL.md, add: "If the draft sounds wrong, edit `voice-examples/` and re-run. The skill will re-anchor on whatever's in there."

Also write the voice example files into `generated-skills/{marketer}/{skill-name}/voice-examples/` so the marketer owns them.

#### Step 3C — `full-transformation` tier

Goal: the skill becomes a *system the marketer can iterate on themselves*. Sub-primitives, affordances, and templates the marketer owns.

Generate a directory structure with:

1. **Top-level SKILL.md** — orchestrator. Wires sub-primitives together. Marked `name: {marketer}-{workflow_name}-pipeline`.
2. **One sub-primitive file per seam** in `generated-skills/{marketer}/{skill-name}/skills/*.md`:
   - `gather.md` (addresses `repeated_input_collection`)
   - `format.md` (addresses `judgment_light_formatting`)
   - `route.md` (addresses `multi_tool_context_switching`)
3. **`templates/`** — input-template.md and output-template.md the marketer can edit directly.
4. **`voice-examples/`** — 3-5 examples (more than regular-integration, since the marketer is now editing voice rules themselves).
5. **`# Affordance:` markers** — every place a marketer might want to swap behavior is marked with a single-line comment naming what to change. Examples:
   - `# Affordance: change the output word count by editing this template's `## Word count` field`
   - `# Affordance: swap the voice rules by editing voice-examples/`
   - `# Affordance: drop a seam by removing the corresponding skills/{seam}.md file`
6. **README inside the generated-skill directory** — `generated-skills/{marketer}/{skill-name}/README.md` that explains the affordances in 200 words. The marketer reads this *first*.

### Step 4: Write the skill to disk

Create the directory `generated-skills/{marketer}/{skill_name}/` if it does not exist. Write all files generated in Step 3 to their correct paths.

If a directory already exists at that path, do not overwrite it silently. Print a warning, append a numeric suffix (`-v2`, `-v3`), and write to the new directory.

After writing, run the skill-conformance check:

```bash
python3 scripts/validate-skill.py generated-skills/{marketer}/{skill_name}/SKILL.md
```

If the validator fails, stop and surface the error. Do not declare success on a malformed SKILL.md — reviewers will install it.

### Step 5: Print summary

Present this 5-line summary:

```
**Skill Scaffolded**
- **Marketer / skill:** {marketer} / {skill_name}
- **Tier:** {tier}
- **Primary seam addressed:** {seam_id} — {one-line description}
- **Saved to:** generated-skills/{marketer}/{skill_name}/
- **Try first:** {one concrete next action — e.g., "Open the SKILL.md and read the input section. Then paste your three sources and run."}
```

If the next step is checkpointing maturity, hint at it: "When you've run this skill at least twice, run the maturity-checkpoint primitive to update {marketer}'s tier."

## What this primitive does *not* do

- It does not test the generated skill. The marketer runs it; if it fails, that is the next workflow to capture (the meta-pattern: skill-iteration is itself a captured workflow).
- It does not enforce voice authenticity. Voice anchors are anchors, not training data. Generated output will read like the marketer only after a few iteration cycles — that is part of the maturity progression.
- It does not promote a marketer between tiers. The tier is an *input*, not a decision the primitive makes. Tier promotion is the maturity-checkpoint primitive's job (Primitive 3).
- It does not generate skills for any platform other than Claude Code. Cross-platform skill generation (Claude Desktop, OpenAI Assistants, etc.) is future work.
- It does not validate that the generated skill *actually addresses* the seam — a static markdown file is hard to evaluate without running it. The conformance check (Step 4) only validates the skill's *shape*. Marketer feedback after the first run validates the *fit*.
