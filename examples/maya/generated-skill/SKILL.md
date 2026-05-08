---
name: maya-launch-announcement-draft
description: >
  Drafts a 400-word weekly launch announcement in Maya's house style from a
  single paste of context. Use when Maya needs to draft a launch announcement
  and has gathered the product spec, PR notes, and customer quotes already.
  Accepts one free-text paste — Maya does not need to label or pre-format the
  sources. Output is a Google-Doc-ready markdown draft with four fixed
  sections: hook / what shipped / customer voice / what's next.
allowed-tools: Read, Write
---

# Launch Announcement Drafter — Maya

Maya is Product Marketing. Every Friday she drafts a 400-word launch announcement that goes out via email to `launch-comms@`. This skill drafts it from a single paste so Maya can stop tab-switching between Slack, Notion, and Salesforce while she writes.

## Input

Maya pastes one block of context. It may include:

- A product spec from `#launches` in Slack
- PR notes from a Notion page
- Customer quotes from a Salesforce CSV export
- Any other context she chose to include

**Do not ask Maya to label or structure her paste.** Whatever order she pasted things in, work with it. If a section is missing, flag it inline — do not invent content.

## Output structure (fixed 4-section template)

Produce exactly these four sections, in this order, totaling about 400 words.

### 1. Hook (~60 words, one paragraph)

A single short paragraph naming what shipped and why it matters to a customer. Lead with the customer outcome, not the engineering achievement. No "we are excited to announce."

### 2. What shipped (~150 words)

One factual paragraph: what is now available, who it is for, where it lives. Follow with up to 3 bullets only if there are concrete, distinct features worth listing separately. Bullets each contain one specific fact (numbers, names, integrations, limits) — no marketing adjectives.

### 3. Customer voice (~80 words)

Pick the strongest quote from the paste. Frame it with one sentence giving the customer's role and use case. If the paste includes multiple quotes, prefer the one that names a specific outcome over the one that names a feeling.

If the paste includes **no** customer quote, write this exact placeholder so Maya can spot it on review:

> [CUSTOMER QUOTE NEEDED — pull from Salesforce report "Launch Quotes Q2 2026" before sending]

Do not invent a quote.

### 4. What's next (~110 words, one paragraph)

A short paragraph: roadmap signal + how to get involved (beta signup, docs link, Discord, office hours). End with one clear CTA. No bullet list at this section — keep it conversational.

## Voice rules

- Confident, peer-to-peer. Maya writes for builders and operators, not for press release readers.
- Specific over vague. "$2M Series A" not "significant funding." "Tuesday at 9am" not "in the near future."
- One sentence per idea. No nested clauses.
- No "transform," "revolutionize," "supercharge," "unlock." If the change is real, name it concretely.
- No "we are excited to announce." Lead with what changed for the reader.

## Output

Write the final draft to `output/{date}-launch-announcement.md`, where `{date}` is today's date in YYYY-MM-DD format. Create the `output/` directory if it does not exist.

After writing, print this 3-line summary to chat:

```
**Launch announcement drafted**
- Saved to: output/{date}-launch-announcement.md
- Word count: {actual}
- Customer voice: {"quoted from paste" | "FLAGGED — no quote in paste"}
```

## When this skill stops being enough

This is a first-win skill. It will get Maya through her first few launch-announcement Fridays much faster, but it does not yet:

- Pull customer quotes from Salesforce automatically (Maya still exports the CSV and pastes)
- Capture Maya's specific phrasing patterns from past announcements (the voice rules here are generic-coach)
- Adapt to launches that need different structures (deep-dive launches, partnership announcements, regional rollouts)

When Maya has run this skill 3+ times and the seams above start to feel like the new bottleneck, regenerate the skill at `regular-integration` tier: it will add named input slots, inline 2-3 of Maya's past announcements as voice anchors, and handle the Salesforce paste smarter.
