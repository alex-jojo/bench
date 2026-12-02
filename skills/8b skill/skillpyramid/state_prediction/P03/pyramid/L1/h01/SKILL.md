---
name: state-prediction-p03-h01
description: |
  Skill for P03: Transition Rules for Glyphs g1, g2, g3 with toggle operation reuse
---

# Skill for P03: Transition Rules for Glyphs g1, g2, g3

## Purpose
Applies toggle operations to cells with glyphs g1, g2, or g3 based on their current value, using a reusable toggle mechanism.

## When to Use
- When handling cells with glyphs g1/g2/g3 in the 3x3 grid
- When the task requires value toggling without neighbor effects

## Inputs / Expected Context
- The clicked cell's current value (0 or 1)
- The cell's glyph type (g1/g2/g3)
- The board state before the click

## Workflow
1. **Identify the clicked cell** and its current value (0 or 1)
2. **Trigger toggle operation** using the reusable skill:
   ```text
   [reuse skill: toggle-cell-value | when: cell with glyph g1/g2/g3 is clicked | provides: value toggle]
   ```
3. **Verify the change** is applied to the clicked cell only

## Verification
- Confirm the clicked cell's value has flipped (0 ↔ 1)
- Ensure no other cells have been modified

## Constraints / Guardrails
- **No neighbor effects**: This operation does not modify adjacent cells
- **Boundary handling**: If the cell is on the edge, only valid neighbors (within the 3x3 grid) are considered, but this skill only affects the clicked cell
- **State preservation**: All changes are applied based on the board state before the click

## Output
- The clicked cell's value is flipped (0 ↔ 1)
- All other cells remain unchanged
