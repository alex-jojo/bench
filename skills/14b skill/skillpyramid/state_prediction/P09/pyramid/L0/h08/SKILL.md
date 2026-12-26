---
name: state-prediction-p09-h08
description: |
  Skill for Instance P09
---

# Skill for Instance P09

## Glyph g1 (buttons D, E, F, I)
**Rule**: When a g1 cell is clicked:
- If the cell is **1**, it flips **itself** and the **cell directly below** (row+1, same column). If the cell below is out of bounds, only self is flipped.
- If the cell is **0**, it flips **only itself**.

**Evidence**:
- **Trajectory H08, Step 1**: Clicking D (g1, value 1) flipped D (from 1→0) and G (from 1→0) (cell below D).
- **Trajectory H08, Step 2**: Clicking I (g1, value 0) flipped I (from 0→1), with no other changes.

## Glyph g2 (buttons A, C)
**Rule**: When a g2 cell is clicked:
- If the cell is **1**, it flips **itself** and the **cell to the left** (same row, column-1). If no left neighbor exists, only self is flipped.
- If the cell is **0**, it flips **only itself**.

**Evidence**:
- **Trajectory H08, Step 4**: Clicking A (g2, value 1) flipped A (from 1→0), with no left neighbor.
- **Trajectory H08, Step 5**: Clicking C (g2, value 1) flipped C (from 1→0) and B (from 0→1) (left neighbor of C).

## Glyph g3 (buttons G, H)
**Rule**: When a g3 cell is clicked:
- It flips **only itself**, regardless of its original value (0 or 1).

**Evidence**:
- **Trajectory H08, Step 3**: Clicking G (g3, value 0) flipped G (from 0→1), with no other changes.
- **Uncertainty**: No observed data for g3 cells with value 1. This rule is provisional and requires further testing.

## Application Procedure
1. **Identify the glyph** of the clicked cell.
2. **Check the original value** (0 or 1) of the clicked cell.
3. Apply the corresponding rule:
   - **g1**: Flip self and cell below if original value is 1; flip self only if 0.
   - **g2**: Flip self and left neighbor (if exists) if original value is 1; flip self only if 0.
   - **g3**: Flip self only (provisional rule; untested for value 1).
4. **Clip changes at board boundaries** (e.g., no cell below a bottom-row cell).
5. **Apply all changes simultaneously** using the original board state before the click.

**Unresolved Cases**:
- The behavior of g3 when clicked on a cell with value 1 is untested. Further observations are needed to confirm or revise this rule.
