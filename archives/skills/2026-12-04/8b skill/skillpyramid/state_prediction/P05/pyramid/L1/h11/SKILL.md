---
name: state-prediction-p05-h11
description: |
  Skill for P05: Glyph Transition Rules
---

# Skill for P05: Glyph Transition Rules

## Purpose
Apply glyph-specific transition rules for state prediction tasks.

## When to Use
- Clicking a cell with glyph g1, g2, or g3 in a 3x3 grid.

## Inputs / Expected Context
- A cell identifier (A-I) and its current state (0 or 1).

## Workflow
1. **Identify Glyph**: Determine the glyph of the clicked cell (g1, g2, or g3).
2. **Check Value**: Note the cell's value before clicking (0 or 1).
3. **Apply Rule**:
   - **g1**: [reuse skill: state-prediction-p05-g2-toggle | when: g1 cell clicked | provides: toggle itself]  
     Toggle itself and the cell two rows down in the same column (if 1); toggle itself (if 0).
   - **g2**: [reuse skill: state-prediction-p05-g2-toggle | when: g2 cell clicked | provides: toggle itself]
   - **g3**: Toggle itself and the cell to the right in the same row (if 1); toggle itself (if 0).
4. **Boundary Handling**: If the target cell is out of bounds, the toggle is applied only to valid cells.

## Verification
- Confirm the clicked cell's state has changed according to its glyph's rule.
- Ensure no unintended modifications to other cells.

## Constraints / Guardrails
- Only applicable to g1, g2, or g3 cells.
- No effects on neighboring cells or other glyphs.
- Assumes no chained interactions or delayed effects.

## Output
- The clicked cell's value is modified according to its glyph's transition rule.
