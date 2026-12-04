# Predict Board State After g3 Click

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict the board state after clicking a g3 glyph on a cell with value 1 in a 3x3 grid using the transition rules derived from observed trajectories.

## Possible Strategies
Apply the glyph-specific transition rule for g3 when clicking a 1, toggling the cell itself using the toggle-cell-value mechanism. No neighbor cells are affected in this case.

## Retrieved Lessons
- **toggle-cell-value**: Provides the mechanism for flipping a single cell's value between 0 and 1.
- **state-prediction-p10-h16**: Confirms that clicking a g3 cell with value 1 triggers a self-toggle via toggle-cell-value.
- **state-prediction-p10-h05**: Validates that clicking a g3 cell with value 1 results in a self-toggle only.

## Execution Checklist
1. **Identify the clicked cell's position and value**:
   - Clicked cell: C (position 2 in the state_order "ABCDEFGHI")
   - Pre-click value: 1 (as specified in the task)
2. **Apply the g3 transition rule for value 1**:
   - Use the toggle-cell-value mechanism to flip the cell's value from 1 to 0.
   - No neighbor cells are affected.
3. **Apply changes simultaneously using the original board state**:
   - Original board: `111001011`
   - After toggling cell C (position 2): `110001011`

## Cautions
- Transition rules for g3 may differ based on cell value (0 vs. 1). This skill assumes the rule for value 1 (self-toggle only).
- Neighbor definitions (e.g., left, down) may vary between glyphs, but no neighbor changes are required for g3 when clicking a 1.
- Changes must be applied simultaneously using the original board state to avoid chained effects.

Current observations and environment feedback always override this skill.