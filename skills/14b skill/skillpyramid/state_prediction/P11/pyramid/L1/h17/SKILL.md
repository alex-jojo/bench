---
name: state-prediction-p11-h17
description: |
  Skill for Instance P11 with reused cell-toggle-self operation
---

# State Prediction for Instance P11

## Purpose
Predict board state changes for Instance P11 using glyph-specific rules with a reused self-toggle operation.

## When to Use
When executing clicks on glyphs (g1, g2, g3) for Instance P11, following the specific neighbor interaction rules while reusing the core self-toggle capability.

## Inputs / Expected Context
- A 3x3 board state with cells labeled 0 or 1
- A clicked cell identified by its position (A-I)
- Original board state for simultaneous updates
- Glyph-specific neighbor interaction rules

## Workflow
1. Identify the clicked cell's glyph and current value (0 or 1)
2. [reuse skill: cell-toggle-self | when: any click | provides: toggle clicked cell value]
3. For g1:
   - If original value was 1, determine neighbor direction (down if possible, else right)
   - Flip the identified neighbor (if exists)
4. For g3:
   - If original value was 1, flip the right neighbor (if exists)
5. Apply all changes simultaneously using original values
6. Clip at board boundaries, keep other cells unchanged

## Verification
Confirm:
- Clicked cell value is toggled via cell-toggle-self
- Neighbor cells are flipped according to original glyph rules
- No unintended cell modifications
- All changes applied simultaneously using original state

## Constraints / Guardrails
- Requires original state for simultaneous updates
- Neighbor interactions depend on original clicked value
- Does not handle unknown g3 behavior on 0
- Assumes board boundaries prevent invalid neighbor access

## Output
Board state with:
- Clicked cell toggled (via cell-toggle-self)
- Appropriate neighbor cells modified per glyph rules
- All other cells unchanged
