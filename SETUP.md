# Setup

## Claude Code (CLI)

This skill runs in Claude Code as a project-scoped skill. There are no external dependencies — no API keys, no databases, no third-party services.

### Install

1. Clone the repo:
   ```
   git clone https://github.com/bizzar0helldemon/marketer-ai-accelerator-skill.git
   cd marketer-ai-accelerator-skill
   ```

2. Add the project directory to your Claude Code session:
   ```
   claude --add-dir .
   ```

3. Verify the install:
   ```
   bash scripts/verify.sh
   ```

   Expected output:
   ```
   [OK] SKILL.md present
   [OK] All three primitives present
   [OK] Voice guide present
   [OK] Worked example present
   ```

### First run

Try the worked example:

```
Run the Day-1 loop on Maya from Product Marketing.
Her highest-pain workflow is the weekly launch announcement.
```

The skill will:

1. Capture the workflow into `workflows/maya/launch-announcement.yaml`
2. Generate a first-win skill into `generated-skills/maya/launch-announcement/SKILL.md`
3. Write a maturity checkpoint into `checkpoints/{today}/maya.md`

For pre-generated outputs (so reviewers can see results without running the skill), see [examples/maya/](examples/maya/).

### Invoke a single primitive

```
Capture Maya's launch-announcement workflow.
```

```
Scaffold a first-win skill from workflows/maya/launch-announcement.yaml.
```

```
Check Maya's maturity progress.
```

## Claude Desktop

Out of scope for v1. The full skill assumes a writable filesystem (the `workflows/`, `generated-skills/`, and `checkpoints/` directories). A future version may produce checkpoint Artifacts directly in Claude Desktop — see `DESIGN.md` for the dual-surface pattern that worked for the TLDR Demo Skill.

## Required tools

The skill uses only Claude's built-in tools: `Read`, `Write`, and `Bash`. No web access, no MCP servers, nothing leaves the marketer's machine.

The privacy property is intentional: marketing copy frequently includes unannounced product details. A skill that runs locally avoids the risk of leaking pre-launch material to a third-party API.
