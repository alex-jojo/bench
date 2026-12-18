---
name: dependency-cu11-cu11-r13
description: |
  Sequential Component Installation for Print Readiness with Shared Foundation
---

## Purpose
Installs the critical runtime → glyph → font sequence using a shared foundation skill, then proceeds with text, raster, and print to achieve `print_ready`.

## When to Use
- When requiring foundational components for print readiness
- When starting with empty starting_stock or needing to reset component state

## Inputs / Expected Context
- Available work units (minimum 6 units required)
- No pre-installed components in starting_stock
- Legal installation order constraints must be respected

## Workflow
1. [reuse skill: install-runtime-glyph-font-sequence | when: runtime required | provides: runtime foundation]
2. install_text
3. install_raster
4. install_print

## Verification
- Confirm runtime_ready, glyph_ready, font_ready, text_ready, raster_ready, and print_ready in available_outputs
- Ensure no image voiding through sequential installation
- Validate work unit consumption (6 units used: 3 for shared sequence, 1 for each remaining component)

## Constraints / Guardrails
- Must use the shared sequence for runtime → glyph → font
- Remaining components (text, raster, print) must follow in exact order
- Missing any component voids the image
- Each installation consumes 1 work unit
- Requires 6 work units minimum
- Cannot install components out of sequence
- Cannot skip components in the shared sequence

## Output
Available_outputs containing runtime_ready, glyph_ready, font_ready, text_ready, raster_ready, and print_ready
