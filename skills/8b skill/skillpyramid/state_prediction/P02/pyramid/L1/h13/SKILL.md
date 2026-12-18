---
name: state-prediction-p02-h13
description: |
  Skill for P02: Transition Rules for Glyphs g1, g2, g3 with core toggle operation
---

# Skill for P02: Transition Rules for Glyphs g1, g2, g3

## Purpose
Apply transition rules for glyphs g1, g2, and g3, using a reusable toggle operation for cell value inversion.

## When to Use
When handling glyph-specific transition rules that involve flipping cell values, with special cases for g3's neighbor interactions.

## Inputs / Expected Context
- The clicked cell's current value (0 or 1)
- The cell's position on the board (row, column)
- The glyph type of the clicked cell (g1, g2, or g3)

## Workflow
1. **Identify glyph** of the clicked cell.
2. **Check its value** before clicking.
3. **Apply the rule**:
   - For **g1** or **g2**: [reuse skill: toggle-cell | when: clicked cell is g1/g2 | provides: self-toggle]  
     Flip the clicked cell's value.
   - For **g3**:  
     a. [reuse skill: toggle-cell | when: clicked cell is g3 | provides: self-toggle]  
     b. If original value was **1**, flip the right neighbor using the g3-specific neighbor rule.  
     c. If original value was **0**, do not affect neighbors.
4. **Clip boundaries**: Do not affect cells outside the grid.

## Verification
- Confirm the clicked cell's value has changed for g1/g2 or g3 (based on original value).
- Ensure right neighbor is flipped only when g3's original value was 1.
- Validate no other cells are modified.

## Constraints / Guardrails
- Requires explicit handling of g3's neighbor rule for value 1.
- Boundary cells must not trigger neighbor flips beyond the grid.
- Maintains original g3 edge case ambiguity (e.g., step 3's G cell change).

## Output
- Clicked cell's value inverted (0↔1) for g1/g2 or g3 (based on original value).
- Right neighbor flipped if g3's original value was 1.
