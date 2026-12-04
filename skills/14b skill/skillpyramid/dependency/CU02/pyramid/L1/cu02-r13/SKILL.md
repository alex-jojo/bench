---
name: dependency-cu02-cu02-r13
description: |
  Print Component Installation Sequence with Core Prerequisites
---

# Print Component Installation Sequence with Core Prerequisites

## Purpose
Install the Print component with foundational runtime → glyph → font → text → layout prerequisites as a dependency chain.

## When to Use
When installing the Print component (`print_ready`) requires the core foundational sequence as a prerequisite.

## Inputs / Expected Context
- Starting stock with no pre-installed components (`starting_stock` empty)
- No existing outputs in `available_outputs` for runtime, glyph, font, text, layout, raster, or print

## Workflow
1. [reuse skill: core-installation-prerequisites | when: installing print component | provides: runtime, glyph, font, text, layout prerequisites]
2. Install `install_raster` → produces `raster_ready`
3. Install `install_print` → produces `print_ready`

## Verification
Confirm all outputs (`runtime_ready`, `glyph_ready`, `font_ready`, `text_ready`, `layout_ready`, `raster_ready`, `print_ready`) are present in `available_outputs` after execution.

## Constraints / Guardrails
- Reusing `core-installation-prerequisites` must complete before installing `raster` or `print`
- Reinstalling already-ready components (e.g., `raster_ready` after first install) will void the image
- Independent installations (e.g., `install_raster` and `install_print`) may be reordered only if dependencies are satisfied

## Output
Print component (`print_ready`) installed with foundational runtime → glyph → font → text → layout prerequisites and raster layer completed
