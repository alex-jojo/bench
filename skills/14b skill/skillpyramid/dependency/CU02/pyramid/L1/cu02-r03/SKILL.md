---
name: dependency-cu02-cu02-r03
description: |
  Font Installation Sequence with Runtime Prerequisite Delegation
---

# Font Installation Sequence with Runtime Prerequisite Delegation

## Purpose
Install the Font component after establishing the foundational Runtime environment through reuse delegation.

## When to Use
When installing `font_ready` as the final output, after confirming the Runtime prerequisite is satisfied via reuse.

## Inputs / Expected Context
- No specific inputs required beyond the foundational Runtime environment.

## Workflow
[reuse skill: runtime-installation-prerequisite | when: before font installation | provides: runtime_ready]
1. Execute `install_glyph` to produce `glyph_ready` (optional intermediate step observed in trajectory).
2. Execute `install_font` to produce `font_ready`.

## Verification
- Confirm `runtime_ready` is available via the reused skill.
- Ensure `font_ready` is available in the current image for submission.

## Constraints / Guardrails
- Runtime must be installed via the shared prerequisite skill before any component installation.
- Reinstalling Runtime after it is already ready will void the image (inherited from reused skill).

## Output
- `font_ready` (the font component installation output)
