---
name: dependency-cu02-cu02-r15
description: |
  Raster Installation with Core Prerequisites
---

# Raster Installation with Core Prerequisites

## Purpose
Install raster component after ensuring foundational runtime → glyph → font → text → layout sequence is complete as prerequisite dependencies.

## When to Use
When installing `raster_ready` requires the full foundational component sequence as a prerequisite, per documented dependency patterns.

## Inputs / Expected Context
- Starting stock with no pre-installed components (`starting_stock` empty)
- No existing outputs in `available_outputs` for runtime, glyph, font, text, or layout

## Workflow
1. [reuse skill: core-installation-prerequisites | when: foundational prerequisites needed | provides: runtime→glyph→font→text→layout sequence]
2. Install `install_raster` → produces `raster_ready`

## Verification
Confirm `raster_ready` is present in `available_outputs` along with all core sequence outputs (`runtime_ready`, `glyph_ready`, `font_ready`, `text_ready`, `layout_ready`).

## Constraints / Guardrails
- Reusing core-installation-prerequisites will void the image if any component in the sequence is already installed
- Must follow core sequence strictly before raster installation
- Independent installations (e.g., `install_font` and `install_layout`) may be reordered only if dependencies are satisfied

## Output
`raster_ready` installed with all foundational components (`runtime_ready`, `glyph_ready`, `font_ready`, `text_ready`, `layout_ready`) as prerequisite dependencies
