---
name: state-prediction-p03-h04
description: |
  Applies cell value toggle using reusable atomic operation
---

# Provisional Skill for Instance P03

## Purpose
Executes a cell value toggle (0 ↔ 1) using a shared atomic operation, preserving glyph-specific context for task variation.

## When to Use
- When any cell (g1/g2/g3) is clicked
- When the task requires a basic value toggle operation without neighbor effects

## Inputs / Expected Context
- The clicked cell's current value (0 or 1)
- The cell's glyph type (g1/g2/g3)
- The board state before the click

## Workflow
1. **Identify the clicked cell** and its current value (0 or 1)
2. [reuse skill: toggle-cell-value | when: cell is clicked | provides: value toggle]
3. **Preserve others**: Ensure all other cells remain unchanged
4. **Apply the change simultaneously** using the original board state

## Verification
- Confirm the clicked cell's value has flipped
- Ensure no other cells have been modified
- Validate glyph-specific context is preserved for task variation

## Constraints / Guardrails
- **No neighbor effects**: This operation does not modify adjacent cells
- **Boundary handling**: If the cell is on the edge, only valid neighbors (within the 3x3 grid) are considered, but this skill only affects the clicked cell
- **State preservation**: All changes are applied based on the board state before the click

## Output
- The clicked cell's value is flipped (0 ↔ 1)
- All other cells remain unchanged
- Glyph-specific context is preserved for task variation
