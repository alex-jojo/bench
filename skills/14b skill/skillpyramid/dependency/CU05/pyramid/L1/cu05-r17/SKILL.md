---
name: dependency-cu05-cu05-r17
description: |
  Installs Screen component with foundational dependencies via reuse
---

# Screen Installation with Reused Dependency Chain

## Purpose
Install the Screen component after ensuring foundational dependencies (Runtime → Glyph → Font → Text) are met through a reusable chain, then complete with Raster installation.

## When to Use
When installing Screen after confirming foundational dependencies are available, but Raster is not yet installed.

## Inputs / Expected Context
- Starting image with no ready outputs (or reuse `runtime_ready` if available in `starting_stock`)
- `text_ready` from the `runtime-glyph-font-text-chain` skill
- No prior installation of `raster_ready`

## Workflow
1. [reuse skill: runtime-glyph-font-text-chain | when: foundational dependencies needed | provides: text_ready]
2. Install `install_raster` to produce `raster_ready`
3. Install `install_screen` to produce `screen_ready`
4. Submit once `screen_ready` is confirmed

## Verification
- Confirm `screen_ready` is present in `available_outputs` without voiding the image
- Ensure `text_ready` and `raster_ready` are present as prerequisites
- Validate no intermediate steps failed due to missing prerequisites

## Constraints / Guardrails
- Must complete `runtime-glyph-font-text-chain` before installing Raster or Screen
- Raster must be installed before Screen (as observed in original workflow)
- Do not proceed to Screen installation until both `text_ready` and `raster_ready` are confirmed

## Output
`screen_ready`, indicating successful installation of the Screen component with all required dependencies
