---
name: dependency-cu06-cu06-r08
description: |
  **Provisional Skill:**
---

**Provisional Skill:**  
A skill that installs the `preview_ready` component after ensuring a validated sequence of prerequisite installations (runtime, glyph, font, text, layout, pdf) required for dependent components.

## Purpose
Install the `preview_ready` component only after completing a validated sequence of prerequisite installations.

## When to Use
When installing `preview_ready` and ensuring all prerequisite components (runtime, glyph, font, text, layout, pdf) are installed in sequence.

## Inputs / Expected Context
- No direct inputs; relies on system state and installation tools.
- Starting stock includes `runtime_ready` (as per common instructions).
- The `prerequisite-installation-sequence` skill must be successfully executed before this skill.

## Workflow
1. [reuse skill: prerequisite-installation-sequence | when: initial setup | provides: validated prerequisite sequence]
2. [reuse skill: install_preview | when: after prerequisite sequence | provides: preview_ready]

## Verification
- Confirm all six components (runtime_ready, glyph_ready, font_ready, text_ready, layout_ready, pdf_ready) are installed in sequence.
- Validate that `preview_ready` is installed successfully after the sequence.

## Constraints / Guardrails
- Must execute the prerequisite sequence before attempting to install `preview_ready`.
- Single-use installations; reinstallation of already ready components is invalid.
- Cannot be used independently of the prerequisite sequence.

## Output
A validated installation of `preview_ready` after completing the prerequisite sequence of installations.
