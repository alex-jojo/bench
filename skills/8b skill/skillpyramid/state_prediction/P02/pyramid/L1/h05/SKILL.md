---
name: state-prediction-p02-h05
description: |
  Skill for Transition Rules in Instance P02 using toggle-cell
---

# Skill for Transition Rules in Instance P02

## Purpose
Apply cell toggling via the reusable `toggle-cell` skill for all glyphs in Instance P02.

## When to Use
When a cell is clicked in Instance P02 and its value needs to be inverted.

## Inputs / Expected Context
- The clicked cell's current value (0 or 1)
- The cell's position on the board (row, column)
- The glyph type of the clicked cell (g1, g2, or g3)

## Workflow
1. **Identify Clicked Cell:** Determine the clicked cell's value and position.
2. **Trigger Toggle:** Execute [reuse skill: toggle-cell | when: cell is clicked | provides: value toggle] to invert the clicked cell's value.
3. **Leave Neighbors Unchanged:** Ensure no neighboring cells are modified.

## Verification
- Confirm the clicked cell's value has changed
- Ensure no neighboring cells were modified

## Constraints / Guardrails
- No boundary-specific behavior
- No neighbor interactions
- Applies simultaneously to all cells in the board state

## Output
The clicked cell's value is inverted (0↔1) with no changes to other cells
