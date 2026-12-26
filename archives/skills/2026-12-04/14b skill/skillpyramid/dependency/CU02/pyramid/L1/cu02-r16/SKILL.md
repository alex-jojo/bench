---
name: dependency-cu02-cu02-r16
description: |
  Raster Installation Prerequisites with Reused Core Sequence
---

# Raster Installation Prerequisites with Reused Core Sequence

## Purpose
Install raster_ready by reusing the foundational runtime → glyph → font → text → layout sequence as a prerequisite

## When to Use
Before installing raster_ready when the core dependency chain is already defined as a shared prerequisite

## Inputs / Expected Context
- Starting stock with no pre-installed components (starting_stock empty)
- No existing outputs in available_outputs for runtime, glyph, font, text, or layout

## Workflow
1. [reuse skill: core-installation-prerequisites | when: raster installation prerequisites | provides: runtime → glyph → font → text → layout sequence]
2. Install `install_raster` → produces `raster_ready`

## Verification
Confirm `raster_ready` is present in `available_outputs` with all foundational components (`runtime_ready`, `glyph_ready`, `font_ready`, `text_ready`, `layout_ready`) already installed via the reused core sequence

## Constraints / Guardrails
- Reinstalling already-ready components from the core sequence will void the image
- Ensure the core prerequisite sequence is completed before attempting `install_raster`
- Independent installations (e.g., `install_font` and `install_layout`) may be reordered only if dependencies are satisfied

## Output
`raster_ready` installed with foundational prerequisites (`runtime_ready`, `glyph_ready`, `font_ready`, `text_ready`, `layout_ready`) ensured via `core-installation-prerequisites` reuse.
