# Predict Board State After Clicking g3 on Cell I

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict the board state after clicking a g3 cell (I) with value 0 in instance P10, applying glyph-specific transition rules.

## Possible Strategies
Apply the g3 transition rule for value 0: toggle the clicked cell and its left neighbor (if in bounds), using the original board state for simultaneous updates.

## Retrieved Lessons
- **toggle-cell-value**: Provides base mechanism for cell value toggling (0 ↔ 1).
- **state-prediction-p10-h05**: Demonstrates that clicking a g3 cell with value 0 toggles itself and its left neighbor.
- **state-prediction-p10-h14**: Confirms that g3 cells with value 0 toggle themselves (e.g., I from 0 → 1).

## Execution Checklist
1. **Verify the clicked cell's value** (I = 0) from the original board state (`100101000`).
2. **Identify the glyph** of the clicked cell (g3).
3. **Apply the g3 transition rule for value 0**:
   - Toggle the clicked cell (I) from 0 → 1.
   - Toggle the left neighbor (H) from 0 → 1 (since H is in bounds).
4. **Clip changes at board boundaries** (no changes beyond the board).
5. **Apply all changes simultaneously** using the original board state (`100101000`).

## Cautions
- Ensure the **original board state** is used for all calculations.
- Confirm **left neighbor boundaries** (e.g., no left neighbor for column 1).
- Do not assume **chained transitions** or additional neighbor effects beyond evidence.

Current observations and environment feedback always override this skill.