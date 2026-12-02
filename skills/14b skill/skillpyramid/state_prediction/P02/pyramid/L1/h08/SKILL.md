---
name: state-prediction-p02-h08
description: |
  Skill for Instance P02
---

# Skill for Instance P02

## Purpose
Apply glyph-specific state transitions with conditional neighbor effects based on pre-click cell values (0/1) for Instance P02.

## When to Use
When executing state transitions for glyphs g1, g2, or g3 on the 3x3 board of Instance P02, with behavior dependent on the clicked cell's original value.

## Inputs / Expected Context
- Current board state (array of 0/1 values)
- Clicked cell's position (row, column)
- Glyph type of the clicked cell
- Original value of the clicked cell (0 or 1)

## Workflow
1. [reuse skill: glyph-state-conditional-toggle | when: cell clicked | provides: conditional neighbor toggles based on original value]
2. Apply all changes simultaneously using the original board state.
3. Clip changes at board boundaries (no out-of-bounds operations).

## Verification
- Confirm all changes are based on original board state
- Ensure boundary clipping prevents out-of-bounds operations
- Verify no chained clicks are triggered by this operation

## Constraints / Guardrails
- Only applies to single-click operations
- Does not handle multi-step interactions or chained effects
- Requires explicit glyph-specific rules for neighbor effects

## Output
Modified board state with:
- Clicked cell toggled
- Potential neighbor toggles based on original value and glyph rules
- All changes applied simultaneously using original state
