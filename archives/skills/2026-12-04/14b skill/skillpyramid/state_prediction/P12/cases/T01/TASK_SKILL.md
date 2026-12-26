# Predict G2 Click Transition for Instance P12

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict the board state after clicking a g2 cell with value 1 in instance P12, applying glyph-specific transition rules

## Possible Strategies
Apply the g2 transition rule for value 1: toggle self, cell above (if exists), and cell to the left (if exists), using original board state for simultaneous calculation

## Retrieved Lessons
- **cell-toggle**: Core mechanism for inverting cell values (0 ↔ 1)
- **state-prediction-p12-h12**: Confirmed g2 rules: when value is 1, toggle self, cell above (row-1, same column), and cell to the left (same row, column-1)
- **state-prediction-p12-h11**: General framework for glyph-specific rules with boundary clipping

## Execution Checklist
1. **Identify clicked cell**: D (row 2, column 1), value = 1, glyph = g2
2. **Apply cell-toggle**: Invert D's value (1 → 0)
3. **Apply g2 neighbor rules for value 1**:
   - Toggle cell above (A, row 1, column 1): 1 → 0
   - Toggle cell to the left (column 0): out of bounds → no change
4. **Clip at boundaries**: Only A and D are modified
5. **Apply changes simultaneously**: Use original board state (100110011) for calculation

## Cautions
- Only the clicked cell (D) and its valid neighbors (A) are modified
- Changes are applied simultaneously using original state (no chained effects)
- Left neighbor of column 1 is out of bounds and ignored
- No intermediate rewards or feedback are available

Current observations and environment feedback always override this skill.