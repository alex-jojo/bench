---
name: dependency-cu02-cu02-r01
description: |
  Export Installation Sequence with Reused Prerequisites
---

# Export Installation Sequence with Reused Prerequisites

## Purpose
Achieve `export_ready` by combining foundational component installation prerequisites with export-specific steps.

## When to Use
When installing export capabilities requiring the runtime → glyph → font → text → layout dependency chain as a prerequisite.

## Inputs / Expected Context
- Starting stock with no pre-installed components (`starting_stock` empty)
- No existing outputs in `available_outputs` for runtime, glyph, font, text, or layout

## Workflow
1. [reuse skill: core-installation-prerequisites | when: foundational dependencies needed | provides: runtime/glyph/font/text/layout readiness]
2. Install `install_pdf` → produces `pdf_ready`
3. Install `install_export` → produces `export_ready`
4. Submit installation via `submit_installation`

## Verification
Confirm `export_ready` is present in `available_outputs` after execution, with all core prerequisites (`runtime_ready`, `glyph_ready`, `font_ready`, `text_ready`, `layout_ready`) already satisfied.

## Constraints / Guardrails
- Reusing `core-installation-prerequisites` must be done exactly once at the start
- Installation order must follow the sequence strictly to avoid missing prerequisites
- Independent installations (e.g., `install_font` and `install_layout`) may be reordered only if dependencies are satisfied
- Installing `install_export` without `pdf_ready` will void the image

## Output
`export_ready` achieved through the combined sequence of foundational prerequisites and export-specific installations
