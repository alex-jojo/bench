---
name: state-prediction-p02-h09
description: |
  Provisional Skill for Instance P02
---

# Provisional Skill for Instance P02

## Purpose
Predict board state changes after clicking cells with glyph-specific rules, including conditional neighbor effects based on pre-click value (0/1).

## When to Use
When simulating single-cell clicks on a 3x3 board with glyphs g1, g2, or g3, where neighbor effects depend on the clicked cell's original value.

## Inputs / Expected Context
- Current board state (array of 0/1 values)
- Clicked cell's position (row, column)
- Glyph type of the clicked cell
- Original value of the clicked cell (0 or 1)

## Workflow
1. Identify the clicked cell's glyph and original value (0/1)
2. [reuse skill: glyph-state-conditional-toggle | when: glyph-specific neighbor toggles | provides: conditional state updates]
3. Apply all changes simultaneously using the original board state
4. Clip changes at board boundaries

## Verification
- Confirm neighbor toggles match glyph-specific rules (g1: toggle below on 1, g3: toggle right on 1)
- Ensure all changes are based on original board state
- Validate boundary clipping prevents out-of-bounds operations

## Constraints / Guardrails
- Only applies to single-click operations
- Does not handle multi-step interactions or chained effects
- Requires explicit glyph-specific rules for neighbor effects

## Output
Modified board state with:
- Clicked cell toggled
- Potential neighbor toggles based on original value and glyph rules
- All changes applied simultaneously using original state
