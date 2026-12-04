# State Prediction for P07 g3 Click

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict the board state after clicking a g3 glyph on a 0-value cell in instance P07, applying glyph-specific toggle rules.

## Possible Strategies
Apply glyph-specific transition rules to the clicked cell and its neighbors based on its pre-click value (0 or 1). For g3 cells with value 0, toggle the clicked cell and its left neighbor (if within bounds).

## Retrieved Lessons
- **cell-self-toggle**: Toggle cell value without affecting neighbors (base behavior for 0-value g3 cells).
- **state-prediction-p07-h15**: For g3 cells with value 0, toggle self and left neighbor (e.g., clicking B toggles B and A).
- **state-prediction-p07-h16**: Confirm that g3 cells with value 0 trigger neighbor effects (left neighbor toggle) when applicable.

## Execution Checklist
1. **Identify the clicked cell**: Button B (row 1, column 2) with glyph g3 and value 0.
2. **Check pre-click value**: Confirmed as 0 (from initial observation).
3. **Apply g3 rule for 0-value cells**: Toggle the clicked cell (B) and its left neighbor (A) if within bounds.
4. **Clip changes at board boundaries**: A is column 1, so no further left neighbor exists.
5. **Apply changes simultaneously**: Use original board state (100110000) to compute new state.

## Cautions
- Transition rules for g3 differ between 0 and 1 values.
- Neighbor modification patterns are glyph-specific and must be inferred from evidence.
- Changes must be applied simultaneously to the original board state to avoid chained clicks.

Current observations and environment feedback always override this skill.