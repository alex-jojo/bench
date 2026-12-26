---
name: dependency-cu02-cu02-r12
description: |
  Preview Dependency Resolution with Foundational Sequence Reuse
---

# Preview Dependency Resolution

## Purpose
Install `preview_ready` after ensuring the foundational runtime → glyph → font → text → layout sequence is completed

## When to Use
When installing `preview_ready` requires the foundational dependency chain to be fully installed first

## Inputs / Expected Context
- Starting stock with no pre-installed components (starting_stock empty)
- No existing outputs in available_outputs for runtime, glyph, font, text, or layout

## Workflow
1. [reuse skill: core-installation-prerequisites | when: preview installation requires layout_ready | provides: runtime → glyph → font → text → layout sequence]
2. Install `install_preview` → produces `preview_ready`

## Verification
Confirm:
- All foundational outputs (`runtime_ready`, `glyph_ready`, `font_ready`, `text_ready`, `layout_ready`) are present in `available_outputs` from the reused sequence
- `preview_ready` is successfully installed after the sequence completes

## Constraints / Guardrails
- The foundational sequence must be completed before attempting `preview_ready` installation
- Reinstalling components from the foundational sequence will void the image
- Independent installations (e.g., `install_font` and `install_layout`) may be reordered only if dependencies are satisfied

## Output
`preview_ready` installed successfully after completing the foundational runtime → glyph → font → text → layout sequence
