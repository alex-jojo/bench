---
name: state-prediction-p03-h15
description: |
  Skill: Transition Rules for Glyphs g1, g2, g3 with Core Toggle Operation
---

# Skill: Transition Rules for Glyphs g1, g2, g3

## Purpose
Applies glyph-specific toggle operations using a shared cell-value toggle skill, with no neighbor effects observed in this trajectory.

## When to Use
- When handling glyphs g1, g2, or g3 in the 3x3 grid
- When the task requires glyph-specific toggle operations without neighbor interactions

## Inputs / Expected Context
- The clicked cell's glyph type (g1/g2/g3)
- The cell's current value (0 or 1)
- The board state before the click

## Workflow
1. **Identify the clicked cell's glyph** (g1, g2, or g3)
2. **Apply the shared toggle operation** using [reuse skill: toggle-cell-value | when: clicking any cell | provides: toggle cell value]
3. **Glyph-specific adjustments** (if any) are handled by the core toggle skill
4. **Apply changes simultaneously** using the original board state

## Verification
- Confirm the clicked cell's value has flipped (0 ↔ 1)
- Ensure no other cells have been modified
- Verify no neighbor effects occurred as per observed trajectory

## Constraints / Guardrails
- **No neighbor effects**: This skill does not modify adjacent cells
- **Boundary handling**: If the cell is on the edge, only valid neighbors (within the 3x3 grid) are considered, but this skill only affects the clicked cell
- **State preservation**: All changes are applied based on the board state before the click

## Output
- The clicked cell's value is flipped (0 ↔ 1)
- All other cells remain unchanged
- No neighbor cells are modified
