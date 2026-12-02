---
name: state-prediction-p02-h11
description: |
  Skill for Instance P02 with reused glyph-state-conditional-toggle logic
---

# State Prediction for Instance P02

## Purpose
Apply glyph-specific state transition rules for Instance P02 using the shared glyph-state-conditional-toggle capability.

## When to Use
When solving Instance P02's state prediction puzzle, where each glyph (g1, g3, g2) has unique value-dependent toggle rules.

## Inputs / Expected Context
- Current board state (3x3 grid of 0/1 values)
- Clicked cell position (A-I)
- Glyph type of the clicked cell
- Original value of the clicked cell (0 or 1)

## Workflow
1. Identify the clicked cell's glyph type and original value
2. Use the [reuse skill: glyph-state-conditional-toggle | when: glyph-specific toggle | provides: conditional neighbor effects] to:
   - Toggle the clicked cell's value
   - Apply glyph-specific neighbor effects based on original value
   - Enforce boundary clipping and simultaneous state updates
3. Verify the resulting board state matches glyph-specific rules:
   - g1: Toggles below neighbor if original value was 1
   - g3: Toggles right neighbor if original value was 1
   - g2: No neighbor effects

## Verification
- Confirm all changes are based on original board state
- Ensure boundary clipping prevents out-of-bounds operations
- Validate neighbor effects match glyph-specific rules

## Constraints / Guardrails
- Only applies to single-click operations
- Does not handle multi-step interactions or chained effects
- Requires explicit glyph-specific rules for neighbor effects

## Output
Modified board state with:
- Clicked cell toggled
- Potential neighbor toggles based on original value and glyph rules
- All changes applied simultaneously using original state
