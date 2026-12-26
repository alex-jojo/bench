---
name: runtime-glyph-installation
description: |
  Installs runtime and glyph components in sequence to satisfy shared prerequisites
---

# Runtime-Glyph Installation Sequence

## Purpose
Installs the critical `runtime_ready` and `glyph_ready` components in sequence to fulfill prerequisite dependencies for higher-level tasks.

## When to Use
- When installing components that require `runtime_ready` or `glyph_ready` as prerequisites
- As a foundational step before installing font, text, layout, or other dependent components

## Inputs / Expected Context
- `starting_stock` must include `runtime_ready` (explicitly stated in all source skills)
- No prior installation of `glyph_ready` required (as per observed failures in source skills)

## Workflow
1. Install `install_runtime` to produce `runtime_ready`
2. Install `install_glyph` to produce `glyph_ready`

## Verification
- Confirm `runtime_ready` and `glyph_ready` are both present in `available_outputs`
- Ensure no irreversible failures occurred during installation

## Constraints / Guardrails
- This sequence must be completed before installing dependent components (font, text, layout, etc.)
- Installing `glyph_ready` without `runtime_ready` voids the image (per observed failures)
- Do not reorder steps; `runtime` must precede `glyph`

## Output
Provides `runtime_ready` and `glyph_ready` for use in higher-level tasks while enforcing critical prerequisite order
