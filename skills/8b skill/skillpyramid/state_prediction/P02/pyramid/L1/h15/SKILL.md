---
name: state-prediction-p02-h15
description: |
  Delegate cell toggling for glyphs g1, g2, g3 using shared atomic skill
---

# Skill: Board Transition Rules for Glyphs g1, g2, g3

## Purpose
Delegate cell toggling for glyphs g1, g2, g3 using the shared atomic operation from toggle-cell.

## When to Use
When handling clicks on cells with glyphs g1, g2, or g3, and only the clicked cell needs to be toggled.

## Inputs / Expected Context
- The clicked cell's current value (0 or 1)
- The cell's position on the board (row, column)
- The glyph type (g1, g2, or g3)

## Workflow
1. Identify the clicked cell's current value (0 or 1)
2. [reuse skill: toggle-cell | when: cell toggle needed | provides: value inversion]
3. Leave all neighboring cells unchanged

## Verification
- Confirm the clicked cell's value has changed
- Ensure no neighboring cells were modified
- Validate the toggle matches the expected glyph behavior

## Constraints / Guardrails
- No boundary-specific behavior
- No neighbor interactions
- Applies simultaneously to all cells in the board state

## Output
The clicked cell's value is inverted (0↔1) with no changes to other cells
