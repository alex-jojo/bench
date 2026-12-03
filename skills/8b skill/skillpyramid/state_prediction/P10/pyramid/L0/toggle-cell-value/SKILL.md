---
name: toggle-cell-value
description: |
  Toggles the clicked cell's value (0 ↔ 1) without affecting neighbors
---

# Toggle Cell Value

## Purpose
Toggle the clicked cell's state between 0 and 1, regardless of glyph or pre-click state.

## When to Use
- When a cell is clicked and needs its value flipped
- As the foundational operation for glyph-specific rules

## Inputs / Expected Context
- The clicked cell's current value (0 or 1)
- The cell's position on the board (for boundary checks)

## Workflow
1. Identify the clicked cell's current value (0 or 1)
2. Flip the value (0 → 1 or 1 → 0)
3. Leave neighboring cells unchanged
4. Apply the change simultaneously using the original board state

## Verification
- Confirm the clicked cell's value has changed (0 ↔ 1)
- Ensure neighboring cells remain unaffected

## Constraints / Guardrails
- Only affects the clicked cell
- Does not modify neighboring cells
- Respects board boundaries (no wrap-around)
- Must be applied simultaneously with other cell changes

## Output
The clicked cell's value is flipped (0 ↔ 1), with no changes to other cells.
