---
name: dependency-cu07-cu07-r15
description: |
  Sequential Component Installation for Raster Readiness with Shared Prerequisites
---

# Sequential Component Installation for Raster Readiness

## Purpose
Installs components in a validated sequence to achieve raster readiness while respecting shared prerequisites.

## When to Use
- When installing components requiring `runtime_ready` or `glyph_ready` as prerequisites
- As a foundational step before installing font, text, layout, or other dependent components

## Inputs / Expected Context
- `starting_stock` must include `runtime_ready` (explicitly stated in all source skills)
- No prior installation of `glyph_ready` required (as per observed failures in source skills)

## Workflow
1. [reuse skill: runtime-glyph-installation | when: installing runtime and glyph | provides: runtime_ready and glyph_ready]
2. Install `font_ready` using `install_font`
3. Install `text_ready` using `install_text`
4. Install `layout_ready` using `install_layout`
5. Install `raster_ready` using `install_raster`

## Verification
- Confirm `runtime_ready` and `glyph_ready` are both present in `available_outputs` (via reused skill)
- Verify `font_ready`, `text_ready`, `layout_ready`, and `raster_ready` are installed
- Ensure no irreversible failures occurred during installation

## Constraints / Guardrails
- This sequence is critical for tasks requiring `glyph_ready` or `text_ready` dependencies
- Installing `glyph_ready` without `runtime_ready` voids the image (per observed failures)
- Do not reorder steps; `runtime` must precede `glyph`
- The `runtime-glyph-installation` reuse enforces the critical prerequisite order

## Output
Provides `raster_ready` for use in higher-level tasks, with foundational components (`runtime`, `glyph`, `font`, `text`, `layout`) installed in validated sequence
