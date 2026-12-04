---
name: state-prediction-p11-h07
description: |
  Skill for Instance P11
---

# State Prediction for Instance P11

## Purpose
Apply glyph-specific toggle rules to achieve target board states for instance P11.

## When to Use
When executing a click on a cell with a specific glyph (g1, g2, or g3) in the 3×3 grid.

## Inputs / Expected Context
- A 3×3 grid of cells with values 0 or 1.
- A click event on a specific cell identified by its position (A-I).

## Workflow
1. **Determine glyph type** of the clicked cell.
2. **Apply glyph-specific rules**:
   - **g1**: [reuse skill: cell-toggle | when: clicked cell is g1 | provides: toggle clicked cell's value] and toggle the cell directly below (same column, row+1) if within bounds.
   - **g2**: [reuse skill: cell-toggle | when: clicked cell is g2 | provides: toggle clicked cell's value] and toggle the cell two rows below (same column, row+2) if within bounds.
   - **g3**: [reuse skill: cell-toggle | when: clicked cell is g3 | provides: toggle clicked cell's value] only.
3. **Simultaneous application**: Apply all changes based on the original board state before the click.
4. **Boundary clipping**: Ignore out-of-bounds cells during neighbor toggles.

## Verification
- Confirm that the clicked cell's value is toggled using cell-toggle.
- Verify that any additional cells (e.g., below for g1/g2) are toggled according to glyph rules.
- Ensure all changes are applied simultaneously and boundary constraints are respected.

## Constraints / Guardrails
- Do not modify cells outside the 3×3 grid.
- Do not trigger chained clicks or additional operations.
- Apply rules strictly per glyph type and board state.

## Output
A modified board state reflecting the toggles applied by the glyph-specific rules.
