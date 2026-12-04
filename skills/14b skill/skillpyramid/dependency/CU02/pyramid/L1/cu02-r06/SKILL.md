---
name: dependency-cu02-cu02-r06
description: |
  Provisional Skill: Glyph Installation Prerequisites with Foundation Sequence
---

# Glyph Installation Prerequisites with Foundation Sequence

## Purpose
Install glyph-related components with the foundational runtime → glyph → font → text → layout sequence as a prerequisite

## When to Use
When installing glyph-related components that require the foundational dependency chain (runtime, glyph, font, text, layout) as a prerequisite

## Inputs / Expected Context
- Starting stock with no pre-installed components (starting_stock empty)
- No existing outputs in available_outputs for runtime, glyph, font, text, or layout

## Workflow
1. [reuse skill: core-installation-prerequisites | when: installing glyph-related components | provides: foundational runtime → glyph → font → text → layout sequence]
2. Install `install_raster` → produces `raster_ready`
5. Install `install_preview` → produces `preview_ready` (may fail if layout_ready is missing)

## Verification
Confirm all outputs `runtime_ready`, `glyph_ready`, `raster_ready`, and `preview_ready` are present in available_outputs (layout_ready is guaranteed via core-installation-prerequisites)

## Constraints / Guardrails
- Strict installation order must be followed (runtime → glyph → font → text → layout via reuse)
- Reinstalling already-ready components from this sequence will void the image
- This sequence must complete successfully before attempting any dependent installations
- Preview installation may fail if layout_ready is not explicitly verified
