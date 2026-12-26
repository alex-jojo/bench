---
name: dependency-cu08-cu08-r19
description: |
  Provisional Skill: Text Component Installation Sequence with Prerequisite Validation
---

# Text Component Installation Sequence with Prerequisite Validation

## Purpose
Install the Text component while delegating prerequisite validation and sequential dependency management to a shared atomic skill.

## When to Use
When installing the Text component (`text_ready`) and needing to ensure dependencies like `runtime_ready`, `glyph_ready`, and `font_ready` are properly validated and installed in sequence.

## Inputs / Expected Context
- Starting image with known `starting_stock` outputs (e.g., `runtime_ready`, `glyph_ready`).  
- Required output `text_ready` to achieve.  
- Available tools for inspecting and installing components.  

## Workflow
1. [reuse skill: prerequisite-validation-sequential-dependency-management | when: validating prerequisites for text component | provides: sequential dependency management]
2. Install `install_text` only after confirming `runtime_ready`, `glyph_ready`, and `font_ready` are present via the shared validation process.
3. Submit when `text_ready` is explicitly listed in `available_outputs`.

## Verification
- Confirm `text_ready` is present in `available_outputs` after submission.
- Ensure no image voiding occurred during prerequisite validation or installation.

## Constraints / Guardrails
- **No component installation** may proceed without verified prerequisites (managed by shared skill).
- **Redundant installations** (e.g., reinstalling `runtime_ready`) void the image.
- **Independent legal installations** may be reordered, but dependencies must be resolved sequentially (validated by shared skill).

## Output
A completed work image with `text_ready` installed, validated through prerequisite checks, and no image voiding.
