---
name: state-prediction-p02-h06
description: |
  Skill for Instance P02 with glyph-specific conditional toggles
---

# Skill for Instance P02

## Purpose
Predict board state transitions for Instance P02 using glyph-specific rules with conditional neighbor effects based on pre-click cell values. Delegates to [reuse skill: glyph-state-conditional-toggle | when: cell click | provides: conditional toggle logic].

## When to Use
When simulating a single click on a cell in Instance P02's 3x3 grid, where the clicked cell's glyph (g1/g2/g3) and pre-click value (0/1) determine state transitions.

## Inputs / Expected Context
- Current board state (array of 0/1 values for A-I)
- Clicked cell identifier (A-I)
- Glyph type of clicked cell (g1/g2/g3)
- Pre-click value of clicked cell (0 or 1)

## Workflow
1. [reuse skill: glyph-state-conditional-toggle | when: cell click | provides: conditional toggle logic]
   - Toggle clicked cell's value (0 ↔ 1)
   - Apply glyph-specific neighbor effects based on pre-click value:
     - g1: Toggle cell below if original value was 1
     - g3: Toggle cell to the right if original value was 1
     - g2: No neighbor effects
2. Clip changes at board boundaries
3. Apply all changes simultaneously using original board state

## Verification
- Confirm clicked cell toggles correctly
- Validate neighbor toggles match glyph-specific rules (g1: down, g3: right, g2: none)
- Ensure boundary clipping prevents out-of-bounds operations
- Verify no chained clicks are triggered

## Constraints / Guardrails
- Only applies to single-click operations
- Does not handle multi-step interactions
- Requires explicit glyph rules for neighbor effects (see [reuse skill])

## Output
Modified board state with:
- Clicked cell toggled
- Potential neighbor toggles based on original value and glyph
- All changes applied simultaneously using original state
