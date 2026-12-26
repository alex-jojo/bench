---
name: dependency-cu02-cu02-r20
description: |
  Text Installation Prerequisites and Submission Timing
---

# Text Installation Prerequisites and Submission Timing

## Purpose
Provide text-specific installation prerequisites and submission timing, delegating foundational Runtime setup to a shared prerequisite.

## When to Use
After [reuse skill: runtime-installation-prerequisite | when: before text installation | provides: runtime_ready] is complete, and before installing `text_ready`.

## Inputs / Expected Context
- `runtime_ready` (provided by [reuse skill: runtime-installation-prerequisite | when: before text installation | provides: runtime_ready])
- No other specific inputs required beyond what is already in starting_stock.

## Workflow
1. Confirm [reuse skill: runtime-installation-prerequisite | when: before text installation | provides: runtime_ready] has been executed.
2. Install `glyph_ready` and `font_ready` (if required, though order may vary).
3. Execute `install_text` to produce `text_ready`.
4. Confirm `text_ready` is available via inspection.
5. Submit immediately upon achieving `text_ready`.

## Verification
- `text_ready` must be available in the current image to trigger submission.
- `runtime_ready` must be available via [reuse skill: runtime-installation-prerequisite | when: before text installation | provides: runtime_ready] before proceeding.

## Constraints / Guardrails
- Do not reinstall Runtime locally after it is already provided by [reuse skill: runtime-installation-prerequisite | when: before text installation | provides: runtime_ready] (would void the image).
- Submit immediately when `text_ready` is achieved to avoid unnecessary installations that may void the image.

## Output
- `text_ready` (the Text component installation result)
