---
name: state-prediction-p02-h09
description: |
  Skill for Transition Rules of Glyphs g1, g2, g3 with cell toggle reuse
---

# Skill for Transition Rules of Glyphs g1, g2, g3

## Purpose
Apply glyph-specific transition rules using a shared cell toggle operation.

## When to Use
When handling transition rules for glyphs g1, g2, or g3 in the 3x3 grid task.

## Inputs / Expected Context
- The clicked cell's glyph (g1, g2, or g3)
- The clicked cell's current value (0 or 1)
- The cell's position on the board (row, column)

## Workflow
1. **Identify Glyph:** Determine the glyph of the clicked cell (g1, g2, or g3).  
2. **Trigger Toggle:** Use the shared cell toggle operation to flip the clicked cell's value:  
   [reuse skill: TOGGLE-CELL | when: cell toggle | provides: 0↔1 flip]  
3. **Verify State:** Confirm the clicked cell's value has changed while neighbors remain unchanged.  

## Verification
- Confirm the clicked cell's value has changed
- Ensure no neighboring cells were modified
- Validate the toggle matches the glyph's documented behavior

## Constraints / Guardrails
- No boundary-specific behavior
- No neighbor interactions
- Applies simultaneously to all cells in the board state

## Output
The clicked cell's value is inverted (0↔1) with no changes to other cells, following glyph-specific rules.
