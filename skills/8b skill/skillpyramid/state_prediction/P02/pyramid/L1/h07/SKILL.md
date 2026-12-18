---
name: state-prediction-p02-h07
description: |
  Define transition rules for glyphs g1, g2, and g3 using a reusable toggle-cell operation
---

# Skill: Transition Rules for Glyphs g1, g2, and g3

## Purpose
Define transition rules for glyphs g1, g2, and g3 by leveraging a reusable core toggle operation for cell inversion.

## When to Use
When applying glyph-specific transition rules to a clicked cell on a 3x3 board with a reusable toggle operation.

## Inputs / Expected Context
- The clicked cell's glyph (g1, g2, or g3)
- The clicked cell's current value (0 or 1)
- The cell's position on the board (row, column)

## Workflow
1. **Identify Glyph**: Determine the glyph of the clicked cell.
2. **Core Toggle**: [reuse skill: toggle-cell | when: clicking any cell | provides: cell value inversion] to flip the clicked cell's value.
3. **Glyph-Specific Actions**:
   - **g1/g3**: No additional effects.
   - **g2**: Toggle the cell to the left and the cell below.
4. **Boundary Handling**: Ignore neighbors outside the board.

## Verification
- Confirm the clicked cell's value is inverted via toggle-cell.
- Validate glyph-specific neighbor toggles for g2.
- Ensure no unintended changes to other cells.

## Constraints / Guardrails
- No boundary-specific behavior beyond neighbor clipping.
- Neighbor toggles for g2 are glyph-specific and not part of the core operation.
- Applies simultaneously to all cells in the board state.

## Output
- Clicked cell value inverted (0↔1) via toggle-cell.
- Additional neighbor toggles for g2 as specified.
