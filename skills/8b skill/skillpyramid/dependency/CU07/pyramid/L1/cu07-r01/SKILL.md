---
name: dependency-cu07-cu07-r01
description: |
  Sequential Component Installation for Export Readiness with Runtime-Glyph Reuse
---

# Sequential Component Installation for Export Readiness with Runtime-Glyph Reuse

## Purpose
Installs components in a sequence starting with runtime-glyph installation to achieve export readiness, delegating foundational operations to a reusable skill.

## When to Use
- When `runtime_ready` is not available in `starting_stock`
- As a prerequisite for export readiness tasks

## Inputs / Expected Context
- `starting_stock` must contain `runtime_ready` or be empty
- No other components are required for this atomic sequence

## Workflow
1. [reuse skill: runtime-glyph-installation | when: glyph installation | provides: runtime and glyph readiness]
2. Install `font_ready` using `install_font`
3. Install `text_ready` using `install_text`
4. Install `layout_ready` using `install_layout`
5. Install `raster_ready` using `install_raster`
6. Install `pdf_ready` using `install_pdf`
7. Install `export_ready` using `install_export`

## Verification
- Confirm `runtime_ready`, `glyph_ready`, `font_ready`, `text_ready`, `layout_ready`, `raster_ready`, `pdf_ready`, and `export_ready` are all present in `available_outputs`
- Ensure no irreversible failures occurred during installation

## Constraints / Guardrails
- The runtime-glyph sequence is critical for tasks requiring `glyph_ready` or `text_ready` dependencies
- Installing `glyph_ready` without `runtime_ready` voids the image
- Do not reorder steps; the runtime-glyph sequence must precede all other components

## Output
Provides `export_ready` for use in higher-level tasks, with `runtime_ready` and `glyph_ready` as foundational prerequisites
