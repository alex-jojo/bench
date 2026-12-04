# Predict Glyph Transition

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict the board state after clicking a specific glyph (g2) with a known cell value (0) using glyph-specific transition rules.

## Possible Strategies
Apply glyph-specific transition rules to the original board state, considering the clicked cell's value and its neighbors.

## Retrieved Lessons
- **toggle-cell-value**: Provides foundation for cell value manipulation by toggling 0 ↔ 1.
- **state-prediction-p10-h13**: Demonstrates that clicking a g2 cell with value 0 toggles only the clicked cell.
- **state-prediction-p10-h14**: Shows simultaneous state updates using the original board state.

## Execution Checklist
1. **Identify the clicked cell's glyph and value** (g2, value 0).
2. **Apply the glyph-specific rule** for g2:
   - If the cell value is **0**, toggle the clicked cell using [reuse skill: toggle-cell-value | when: cell value is 0 | provides: toggle to 1].
   - No neighbor changes are triggered for g2 when the value is 0.
3. **Clip changes at board boundaries** (no out-of-bounds modifications).
4. **Apply all changes simultaneously** using the original board state.

## Cautions
- Transition rules for g2 when value is 0 are based on limited evidence (state-prediction-p10-h13).
- No neighbor cells are affected for g2 when the clicked cell is 0.
- Changes must be applied to the original board state without triggering chained clicks.

Current observations and environment feedback always override this skill.

## Reuse Plan
[reuse skill: toggle-cell-value | when: the workflow needs toggle-cell-value | provides: Toggle the value of the clicked cell between 0 and 1]