---
name: dependency-cu11-cu11-r18
description: |
  Skill: Prerequisite Dependency for Screen Installation with Runtime-Glyph-Font Foundation
---

## Purpose
Installs runtime, glyph, and font components as foundational prerequisites for screen installation workflows.

## When to Use
- When requiring runtime, glyph, and font as prerequisites for screen installation
- When starting with minimal starting_stock or needing to reset component state

## Inputs / Expected Context
- Available work units (minimum 3 units required)
- No pre-installed components in starting_stock
- Legal installation order constraints must be respected

## Workflow
1. [reuse skill: install-runtime-glyph-font-sequence | when: runtime, glyph, font required | provides: runtime, glyph, font foundation]
2. Inspect available_outputs to confirm `layout_ready` and other prerequisites for `install_screen`
3. Proceed with `install_screen` only if all prerequisites are met

## Verification
- Confirm runtime_ready, glyph_ready, font_ready in available_outputs from sequence installation
- Validate screen installation prerequisites (e.g., layout_ready) are present
- Ensure no image voiding through sequential installation
- Validate work unit consumption (3 units used for sequence, 1 unit for screen installation)

## Constraints / Guardrails
- Must install runtime → glyph → font sequence first (handled by reused skill)
- Missing any component voids the image
- Each installation consumes 1 work unit
- Cannot install components out of sequence
- Requires 4 work units minimum (3 for sequence + 1 for screen)

## Output
Available_outputs containing runtime_ready, glyph_ready, font_ready, and screen_ready (if prerequisites met)
