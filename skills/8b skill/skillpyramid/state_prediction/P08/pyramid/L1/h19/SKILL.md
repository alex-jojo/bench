---
name: state-prediction-p08-h19
description: |
  Applies glyph-specific transition rules using the base toggle operation
---

# State Prediction P08 - Glyph Transition Rules

## Purpose
Applies transition rules for different glyphs using the base toggle operation as the core mechanism.

## When to Use
- When applying glyph-specific transition rules to a 3x3 grid
- After confirming the base toggle operation is available

## Inputs / Expected Context
- Current board state with cell values (0/1)
- Clicked cell's glyph type (g1/g2/g3)
- Clicked cell's position on the 3x3 grid

## Workflow
1. **For g3 (Buttons: A, F, H)**:
   - [reuse skill: toggle-cell-value | when: cell is clicked | provides: base toggle]
   - If value is 0: toggle the right neighbor (if exists)

2. **For g2 (Buttons: C, D, G)**:
   - [reuse skill: toggle-cell-value | when: cell is clicked | provides: base toggle]
   - If value is 0: assume toggle adjacent cells (unconfirmed pattern)

3. **For g1 (Buttons: B, E, I)**:
   - [reuse skill: toggle-cell-value | when: cell is clicked | provides: base toggle]
   - If value is 0: rules remain unconfirmed

4. Apply all changes simultaneously using the original board state
5. Clip at board boundaries for edge cells

## Verification
- Confirm the clicked cell's value has flipped (via base toggle)
- Validate neighbor toggles match glyph-specific patterns
- Ensure no unintended modifications to other cells

## Constraints / Guardrails
- Relies on the base toggle operation being correctly implemented
- Neighbor toggles for g2/g1 are unconfirmed and may require additional validation
- Does not trigger chained clicks
- Maintains original boundary handling rules

## Output
The board state with applied glyph-specific transition rules using the base toggle operation
