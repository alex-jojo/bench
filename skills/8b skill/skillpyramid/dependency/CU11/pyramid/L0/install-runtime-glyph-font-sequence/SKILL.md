---
name: install-runtime-glyph-font-sequence
description: |
  Installs runtime, glyph, and font components in sequence as foundational prerequisites for higher-level outputs
---

### Sequential Foundation Installation

## Purpose
Installs the critical runtime → glyph → font sequence to enable subsequent component readiness workflows.

## When to Use
- When requiring foundational components for export, font, layout, preview, print, raster, screen, or text workflows
- When starting with empty starting_stock or needing to reset component state

## Inputs / Expected Context
- Available work units (minimum 3 units required)
- No pre-installed components in starting_stock
- Legal installation order constraints must be respected

## Workflow
1. [reuse skill: install_runtime | when: runtime required | provides: runtime foundation]
2. [reuse skill: install_glyph | when: glyph required | provides: glyph processing]
3. [reuse skill: install_font | when: font required | provides: font readiness]

## Verification
- Confirm runtime_ready, glyph_ready, and font_ready in available_outputs
- Ensure no image voiding through sequential installation
- Validate work unit consumption (3 units used)

## Constraints / Guardrails
- Must install in exact sequence (runtime → glyph → font)
- Missing any component voids the image
- Each installation consumes 1 work unit
- Cannot install components out of sequence
- Requires 3 work units minimum

## Output
Available_outputs containing runtime_ready, glyph_ready, and font_ready
