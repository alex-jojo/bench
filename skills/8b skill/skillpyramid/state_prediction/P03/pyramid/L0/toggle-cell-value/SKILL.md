---
name: toggle-cell-value
description: |
  Toggles a cell's value (0 ↔ 1) without affecting neighboring cells
---

# Toggle Cell Value

## Purpose
Flips the value of a clicked cell between 0 and 1, leaving all other cells unchanged.

## When to Use
- When a cell with any glyph (g1/g2/g3) is clicked
- When the task requires a basic value toggle operation

## Inputs / Expected Context
- The clicked cell's current value (0 or 1)
- The cell's glyph type (g1/g2/g3)
- The board state before the click

## Workflow
1. **Identify the clicked cell** and its current value (0 or 1)
2. **Toggle the value**:
   - If the cell is 0, change it to 1
   - If the cell is 1, change it to 0
3. **Leave all other cells unchanged**
4. **Apply the change simultaneously** using the original board state

## Verification
- Confirm the clicked cell's value has flipped
- Ensure no other cells have been modified

## Constraints / Guardrails
- **No neighbor effects**: This operation does not modify adjacent cells
- **Boundary handling**: If the cell is on the edge, only valid neighbors (within the 3x3 grid) are considered, but this skill only affects the clicked cell
- **State preservation**: All changes are applied based on the board state before the click

## Output
- The clicked cell's value is flipped (0 ↔ 1)
- All other cells remain unchanged
