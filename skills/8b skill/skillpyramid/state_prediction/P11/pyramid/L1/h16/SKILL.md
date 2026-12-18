---
name: state-prediction-p11-h16
description: |
  Applies toggle-clicked-cell with glyph-specific neighbor rules for g1/g3
---

# State Prediction P11 H16

## Purpose
Applies atomic cell toggling with glyph-specific neighbor interactions for g1 and g3. Handles g2 with no defined rules.

## When to Use
- When predicting state transitions for P11 with g1/g3 glyphs
- When applying base toggle operation with conditional neighbor effects

## Inputs / Expected Context
- Board state with g1/g3 cells
- Clicked cell's original value (0 or 1)
- Neighbor cell values from original board state

## Workflow
1. [reuse skill: toggle-clicked-cell | when: g1/g3 click | provides: cell toggle]
2. For g1: Only toggle clicked cell, leave neighbors unchanged
3. For g3: 
   a. Apply toggle to clicked cell
   b. If original value was 0, flip all neighboring 1s to 0s
   c. Leave other neighbors unchanged
4. Apply all changes simultaneously using original board state

## Verification
- Confirm clicked cell value flipped (0↔1)
- For g3: Verify neighbors with original value 1 flipped to 0 when clicked cell was 0
- Ensure no unintended changes to other cells

## Constraints / Guardrails
- Must use original board state for all calculations
- No neighbor interactions for g1
- Only applies to g1/g3; g2 behavior is undefined
- Preserves boundary conditions with no edge case handling

## Output
- Clicked cell value toggled (0↔1)
- Neighboring g1 cells unchanged
- Neighboring g3 cells modified as per rules
- g2 cells unaffected due to undefined behavior
