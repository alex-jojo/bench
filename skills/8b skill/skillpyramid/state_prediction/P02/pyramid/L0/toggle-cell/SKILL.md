---
name: toggle-cell
description: |
  Flip the clicked cell's value (0↔1) without affecting neighbors
---

# Toggle Cell Value

## Purpose
Invert the state of the clicked cell between 0 and 1. This is the core atomic operation shared by all glyphs.

## When to Use
When a cell is clicked and its value needs to be inverted regardless of glyph type.

## Inputs / Expected Context
- The clicked cell's current value (0 or 1)
- The cell's position on the board (row, column)

## Workflow
1. Identify the clicked cell's current value (0 or 1)
2. Flip the value: 0 becomes 1, 1 becomes 0
3. Leave all neighboring cells unchanged

## Verification
- Confirm the clicked cell's value has changed
- Ensure no neighboring cells were modified

## Constraints / Guardrails
- No boundary-specific behavior
- No neighbor interactions
- Applies simultaneously to all cells in the board state

## Output
The clicked cell's value is inverted (0↔1) with no changes to other cells

[reuse skill: toggle-cell | when: cell-click | provides: value-flip]
