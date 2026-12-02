---
name: toggle-cell-value
description: |
  Toggles the clicked cell's value (0 ↔ 1) regardless of glyph or neighboring cells
---

# Toggle Cell Value

## Purpose
Flip the value of a clicked cell between 0 and 1.

## When to Use
- When a cell is clicked and its value needs to be inverted
- As the base operation for all glyph-specific transition rules

## Inputs / Expected Context
- The cell's current value (0 or 1) before the click
- The cell's position on the 3x3 grid

## Workflow
1. Check the clicked cell's current value (0 or 1)
2. Change the value to its opposite (0 → 1 or 1 → 0)
3. Leave all other cells unchanged
4. Apply the change simultaneously using the original board state

## Verification
- Confirm the clicked cell's value has flipped
- Ensure no other cells were modified

## Constraints / Guardrails
- Does not affect neighboring cells (per observed trajectory data)
- Clips at board boundaries (no action taken for out-of-bounds cells)
- Does not trigger chained clicks

## Output
The clicked cell's value is inverted (0 ↔ 1)

[reuse skill: toggle-cell-value | when: cell value inversion | provides: atomic value flip]
