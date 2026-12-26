---
name: core-installation-prerequisites
description: |
  Delegate to foundational component installation sequence
---

# Core Installation Prerequisites

## Purpose
Delegate to the shared foundational component installation sequence required for higher-level component installations

## When to Use
Before installing any component that depends on the runtime → glyph → font → text → layout sequence (font, layout, PDF, preview, screen, text, raster, print)

## Inputs / Expected Context
- Starting stock with no pre-installed components (starting_stock empty)
- No existing outputs in available_outputs for runtime, glyph, font, text, or layout

## Workflow
[reuse skill: foundational-component-installation | when: foundational sequence required | provides: runtime → glyph → font → text → layout installed]

## Verification
Confirm all outputs `runtime_ready`, `glyph_ready`, `font_ready`, `text_ready`, and `layout_ready` are present in available_outputs

## Constraints / Guardrails
- This skill must complete successfully before attempting any dependent installations
- The foundational-component-installation skill must be available in the skill library
- Reinstalling already-ready components from this sequence will void the image

## Output
All foundational components `runtime_ready`, `glyph_ready`, `font_ready`, `text_ready`, and `layout_ready` installed in sequence, ready to support higher-level component installations
