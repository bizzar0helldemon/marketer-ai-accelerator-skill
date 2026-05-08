# Workflow Capture Primitive

Capture a marketer's manual workflow into a structured YAML document, identifying the three highest-leverage automation seams.

## Input Contract

| Parameter | Type | Required | Description |
|-----------|------|----------|-------------|
| `marketer` | string | yes | The marketer's name or stable identifier (lowercase, no spaces — e.g., `maya`) |
| `workflow_description` | string | yes | Free-text description of the workflow they want captured |
| `workflow_name` | string | no | Optional short name for the workflow (e.g., `launch-announcement`). Inferred from the description if not provided. |

## Output Contract: WorkflowCapture

**Produces:** `WorkflowCapture` — a single YAML document
**Consumed by:** [skills/skill-scaffold.md](skill-scaffold.md)

### Fields

| Field | Type | Required | Description |
|-------|------|----------|-------------|
| `marketer` | string | yes | Stable identifier passed in from input |
| `workflow_name` | string | yes | Lowercase, hyphenated (e.g., `launch-announcement`) |
| `captured_at` | string | yes | ISO date (YYYY-MM-DD) |
| `frequency` | string | yes | One of: `daily`, `weekly`, `biweekly`, `monthly`, `ad-hoc` |
| `trigger` | string | yes | What kicks the workflow off |
| `inputs` | list | yes (min 1) | Each item has `source` and `type` |
| `tools_touched` | list | yes (min 1) | Names of apps/tools used in sequence |
| `pain_points` | list | yes (min 1) | Marketer-stated friction points, verbatim where possible |
| `output` | object | yes | Has `format` and `destination` |
| `reviewer` | string | no | Who reviews before publish, if anyone |
| `three_seams` | list | yes (length 1–3) | Each has `id`, `description`, `leverage` (`low` / `medium` / `high`) |

### Output Template

```yaml
marketer: maya
workflow_name: launch-announcement
captured_at: 2026-05-07
frequency: weekly
trigger: "Friday 9am — product team posts spec to #launches Slack channel"
inputs:
  - source: "#launches Slack channel"
    type: "product spec post"
  - source: "PR notes (Notion)"
    type: "narrative"
  - source: "Customer quotes (Salesforce CSV export)"
    type: "structured CSV"
tools_touched:
  - Slack
  - Notion
  - Salesforce
  - Google Docs
  - Email (review loop)
pain_points:
  - "Re-pasting customer quotes into the right format every week"
  - "Tab-switching between Notion and the doc loses my place"
  - "Waiting on VP Marketing review eats Friday afternoon"
output:
  format: "Google Doc, ~400 words"
  destination: "Email to launch-comms@ list"
reviewer: "VP Marketing"
three_seams:
  - id: repeated_input_collection
    description: "Customer-quote pull from Salesforce happens every week with the same column shape"
    leverage: high
  - id: judgment_light_formatting
    description: "400-word announcement follows a fixed structure: hook, what shipped, customer voice, what's next"
    leverage: medium
  - id: multi_tool_context_switching
    description: "5 tools touched to draft a 400-word doc"
    leverage: high
```

## Instructions

This primitive runs as a **structured conversation** with a marketer (or with a coach summarizing a marketer's workflow). The output is the same regardless of who's at the keyboard. Follow these steps in order.

### Step 1: Parse what's already stated

Read the user's `workflow_description`. Extract any of these fields the user already named:

- `frequency` — look for "weekly", "every Friday", "each sprint", "ad hoc"
- `trigger` — look for "when X", "after Y", "on Z"
- `inputs` — look for source mentions ("from Salesforce", "from #launches")
- `tools_touched` — every named app counts
- `pain_points` — verbatim phrases like "I hate", "the worst part", "it takes forever to"
- `output` — look for output format ("a 400-word doc", "an email", "a deck")
- `reviewer` — "review by", "approved by", "signed off"

For each field that was stated, capture the user's wording. Do **not** paraphrase pain points — verbatim is more honest and surfaces specific seams.

If the user provided a `workflow_name`, use it. Otherwise infer one: take the most distinctive 1–3 words from the description, lowercase, hyphenate. (e.g., "weekly launch announcement" → `launch-announcement`.)

### Step 2: Ask discovery questions for gaps

For each required field (`frequency`, `trigger`, `inputs`, `tools_touched`, `pain_points`, `output`) that was *not* stated in Step 1, ask the marketer a discovery question. Ask **one at a time**. Wait for the answer before asking the next. Voice stays peer-coach (see [skills/voice.md](voice.md)) — short, concrete, no jargon.

Question script — use these phrasings, adjust only for context:

| Field | Question |
|-------|----------|
| `frequency` | "How often does this come up — daily, weekly, monthly, or ad hoc?" |
| `trigger` | "What kicks this off? A calendar event, a Slack ping, a recurring deadline?" |
| `inputs` | "What information do you pull together first? Where does each piece come from?" |
| `tools_touched` | "Walk me through which apps you touch from start to finish." |
| `pain_points` | "Where does this drag the most — the gathering, the writing, the review loop, or the back-and-forth?" |
| `output` | "What does the finished thing look like? How long, what format, where does it land?" |
| `reviewer` (optional) | "Anyone review it before it goes out? What do they usually flag?" |

If the marketer's answer to `pain_points` is generic ("it's just slow"), follow up once: "Pick the worst 5 minutes of the workflow. Walk me through what's happening then." Specific pain phrases are how seams get scored — generic pain produces generic skills.

### Step 3: Apply the three-seam heuristic

Evaluate each of the three seams against the captured fields. A seam fires if its trigger condition is met. Score each fired seam `low` / `medium` / `high` using the rules below.

**Seam A — `repeated_input_collection`**
- **Fires if:** any input has a clearly templated shape (CSV export, Slack channel pull, Notion database query, Salesforce report) AND `frequency` is weekly or more often. OR: 2+ inputs come from the same source every cycle.
- **Score:**
  - `high` — fires AND the marketer named pain in input gathering (e.g., "re-pasting", "exporting again", "pulling the same report")
  - `medium` — fires AND `frequency` is at least weekly, but no input-gathering pain mentioned
  - `low` — fires AND `frequency` is monthly or ad-hoc

**Seam B — `judgment_light_formatting`**
- **Fires if:** `output` has a fixed shape (specific word count, named template, recurring section structure). OR: the marketer mentioned "house style", "template", "format", or "match the existing".
- **Score:**
  - `high` — fires AND the marketer named pain in formatting / templating / matching style
  - `medium` — fires structurally (output has a fixed shape) without explicit formatting pain
  - `low` — fires only on a soft signal (output is "usually" a doc, no fixed structure)

**Seam C — `multi_tool_context_switching`**
- **Fires if:** `tools_touched` has 3 or more items.
- **Score:**
  - `high` — fires AND the marketer named pain in switching, tab-juggling, copy-pasting between apps, or losing context
  - `medium` — fires (3+ tools) without explicit context-switching pain
  - `low` — exactly 3 tools and one of them is just email-for-review

If **zero seams fire**, ask one more question: "Walk me through the most repetitive 5 minutes of this workflow." Repetitive minutes almost always point to a seam — re-evaluate after the answer.

If **all three seams fire at `high`**, that is a high-priority workflow. Note it in the summary.

### Step 4: Write the YAML

Write the captured workflow to `workflows/{marketer}/{workflow_name}.yaml`. Match the Output Template above exactly — same field order, same indentation style, same quoting style on strings that contain colons.

If the directory `workflows/{marketer}/` does not exist, create it.

If a file already exists at that path, do not overwrite it silently. Print a warning, append a numeric suffix (`-v2`, `-v3`), and write to the new path. Re-captures are valuable — they show how the marketer's understanding of their own workflow has changed.

### Step 5: Print summary

After writing the file, present this 4-line summary to the user:

```
**Workflow Captured**
- **Marketer / workflow:** {marketer} / {workflow_name}
- **Frequency:** {frequency}
- **Highest-leverage seam:** {seam_id} — {seam_description} ({score})
- **Saved to:** workflows/{marketer}/{workflow_name}.yaml
```

If multiple seams scored `high`, list all of them on the "Highest-leverage seam" line, separated by commas.

If the next step is scaffolding a skill, hint at it: "When you're ready to scaffold a skill for this, point me at this YAML and tell me the tier (`first-win`, `regular-integration`, or `full-transformation`)."

## What this primitive does *not* do

- It does not connect to live marketing systems. The capture is a structured-conversation tool, not a Slack or Notion integration. (See `DESIGN.md` Decision 6.)
- It does not score the workflow's *business impact*. The three-seam heuristic flags *automation* opportunity, not strategic priority. A coach combines the seams with business context to pick the workflow to automate first.
- It does not validate that the seams are *automatable* by current AI. A workflow that is 100% judgment work (e.g., a CMO-level positioning decision) might fire on `multi_tool_context_switching` and still be the wrong skill to scaffold. Coach judgment overrides the heuristic.
- It does not capture the marketer's voice. Voice capture is a Primitive 2 concern — it reads `voice-examples/` separately. Primitive 1 captures *structure*, not style.
