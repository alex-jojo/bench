---
name: state-prediction-p02-h01
description: |
  Apply glyph-specific transition rules using the toggle-cell atomic operation
---

# Transition Rules for Glyphs g1, g2, g3

## Purpose
Apply glyph-specific transition logic by delegating cell inversion to the toggle-cell skill.

## When to Use
When a cell with glyph g1, g2, or g3 is clicked and requires value inversion based on its glyph type.

## Inputs / Expected Context
- The clicked cell's current value (0 or 1)
- The cell's position on the board (row, column)
- The glyph type of the clicked cell (g1, g2, or g3)

## Workflow
1. **Identify Glyph**: Determine the glyph of the clicked cell (g1, g2, or g3).  
2. **Trigger Toggle**: [reuse skill: toggle-cell | when: glyph identified | provides: cell value inversion]  
3. **Verify Outcome**: Confirm the clicked cell's value has changed and neighbors remain unaffected.

## Verification
- Confirm the clicked cell's value has changed
- Ensure no neighboring cells were modified

## Constraints / Guardrails
- No boundary-specific behavior
- No neighbor interactions
- Applies simultaneously to all cells in the board state

## Output
The clicked cell's value is inverted (0↔1) with no changes to other cells
