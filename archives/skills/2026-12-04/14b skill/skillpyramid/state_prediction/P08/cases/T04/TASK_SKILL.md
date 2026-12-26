# Predict Board State for Instance P08

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict the final board state after clicking a specific cell (E, g1) with a known value (1) in a 3x3 grid using glyph-specific transition rules.

## Possible Strategies
Apply the toggle-cell-value operation for the clicked cell and follow glyph-specific neighbor rules based on the cell's pre-click value. For g1 cells with value 1, toggle the cell directly above if within bounds.

## Retrieved Lessons
- **toggle-cell-value**: Provides the base operation to flip the clicked cell's value (0 ↔ 1).
- **state-prediction-p08-h18**: Demonstrates that clicking a g1 cell with value 1 triggers a self-toggle and toggles the cell directly above (if within bounds).
- **state-prediction-p08-h06**: Confirms that clicking a g1 cell with value 1 toggles the cell itself and the cell directly below (contradicts h18 but highlights uncertainty in rules).

## Execution Checklist
1. **Identify the clicked cell**: E (g1, row 2, column 2).
2. **Check the cell's value before the click**: 1 (as provided in the task).
3. **Apply toggle-cell-value**: Flip E's value from 1 to 0.
4. **Apply glyph-specific neighbor rules for g1 (value 1)**: Toggle the cell directly above E (B, row 1, column 2) from 0 to 1.
5. **Clip changes at board boundaries**: No out-of-bounds cells to toggle.
6. **Apply all changes simultaneously using the original board state**:
   - Original board: `101011101` → A=1, B=0, C=1, D=0, E=1, F=1, G=1, H=0, I=1.
   - After changes: B=1, E=0.
   - Final board: `111001101`.

## Cautions
- **Rule ambiguity**: Conflicting evidence exists in retrieved skills (e.g., h18 suggests toggling the cell above, while h06 suggests toggling the cell below for g1 with value 1). This skill assumes the rule from h18.
- **No chained effects**: Only the clicked cell and its specified neighbor are toggled; no further changes are triggered.
- **Boundary checks**: Ensure neighbor cells exist before toggling (e.g., no cell above B, no cell below I).

Current observations and environment feedback always override this skill.