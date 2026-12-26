---
name: dependency-cu05-cu05-r18
description: |
  Screen Installation Prerequisites with Reused Dependency Chain
---

# Screen Installation Prerequisites with Reused Dependency Chain

## Purpose
Ensure foundational dependencies are met before attempting screen installation by reusing the shared runtime-glyph-font-text dependency chain.

## When to Use
When preparing to install `screen_ready` and needing to verify foundational dependencies are in place.

## Inputs / Expected Context
- Starting image with no ready outputs (or reuse `runtime_ready` if available in `starting_stock`).
- No prior installations of glyph, font, or text components.

## Workflow
1. [reuse skill: runtime-glyph-font-text-chain | when: base dependencies required | provides: runtime → glyph → font → text chain]
2. Verify `text_ready` is present in `available_outputs` without voiding the image.
3. If `text_ready` is confirmed, proceed to install `screen_ready` after ensuring additional prerequisites (e.g., `layout_ready`, `raster_ready`) are met.

## Verification
- Confirm `text_ready` is present via the reused dependency chain.
- Ensure no intermediate steps failed due to missing prerequisites in the reused chain.

## Constraints / Guardrails
- Must rely on the reused chain's exact sequence: runtime → glyph → font → text. Do not skip steps.
- Do not proceed to install `screen_ready` without confirming `text_ready` from the reused chain.
- If `screen_ready` installation fails, inspect for additional unmet prerequisites beyond the reused chain.

## Output
`screen_ready` installation readiness, contingent on successful completion of the reused dependency chain and any additional prerequisites.
