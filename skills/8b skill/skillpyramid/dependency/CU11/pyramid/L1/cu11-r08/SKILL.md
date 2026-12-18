---
name: dependency-cu11-cu11-r08
description: |
  Installs the layout component after completing the foundational runtime → glyph → font sequence
---

## Purpose
Installs the `layout_ready` component after completing the foundational runtime → glyph → font sequence.

## When to Use
- When requiring layout readiness after foundational components
- When starting with empty starting_stock or needing to reset component state

## Inputs / Expected Context
- Available work units (minimum 4 units required: 3 for sequence + 1 for layout)
- No pre-installed components in starting_stock
- Legal installation order constraints must be respected

## Workflow
1. [reuse skill: install-runtime-glyph-font-sequence | when: foundational components required | provides: runtime, glyph, font]
2. [reuse skill: install_layout | when: layout required | provides: layout foundation]

## Verification
- Confirm runtime_ready, glyph_ready, font_ready, and layout_ready in available_outputs
- Ensure no image voiding through sequential installation
- Validate work unit consumption (4 units used)

## Constraints / Guardrails
- Must complete the runtime → glyph → font sequence before layout installation
- Missing any component voids the image
- Each installation consumes 1 work unit
- Cannot install components out of sequence
- Requires 4 work units minimum

## Output
Available_outputs containing runtime_ready, glyph_ready, font_ready, and layout_ready
