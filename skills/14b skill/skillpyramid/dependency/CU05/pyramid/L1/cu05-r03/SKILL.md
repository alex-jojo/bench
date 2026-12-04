---
name: dependency-cu05-cu05-r03
description: |
  Font Installation with Reused Dependency Chain
---

# Font Installation with Reused Dependency Chain

## Purpose
Install the Font component by reusing the shared runtime-glyph-font-text dependency chain to ensure foundational prerequisites are met.

## When to Use
When a work order requires `font_ready` and the foundational dependencies (Runtime → Glyph → Font → Text) are not already present in the starting image.

## Inputs / Expected Context
- Starting image with no ready outputs (or partial dependencies, if reuse is permitted)
- No prior installation of `font_ready` or `text_ready`

## Workflow
[reuse skill: runtime-glyph-font-text-chain | when: need font_ready | provides: font_ready]
5. Submit once `font_ready` is confirmed in `available_outputs`.

## Verification
- Confirm `font_ready` is present in `available_outputs` without voiding the image.
- Ensure `text_ready` is also present, verifying the shared chain completed successfully.
- Validate no intermediate steps failed due to missing prerequisites.

## Constraints / Guardrails
- Must reuse the `runtime-glyph-font-text-chain` skill to install dependencies in sequence.
- Cannot proceed if the reused chain fails (e.g., missing `runtime_ready`).
- Submit only after confirming both `font_ready` and `text_ready` are available.

## Output
`font_ready`, with `text_ready` as a verified side effect from the shared dependency chain.
