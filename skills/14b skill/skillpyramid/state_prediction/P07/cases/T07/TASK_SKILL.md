# State Prediction for P07 g3 Toggle

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict the board state after clicking a g3 glyph (button B) when the clicked cell value is 1, following glyph-specific rules for instance P07.

## Possible Strategies
Apply the glyph-specific toggle rule for g3: when a g3 cell is 1, toggle itself and the cell to its left (if within bounds). Use the original board state for simultaneous updates and clip at boundaries.

## Retrieved Lessons
- **cell-self-toggle**: Toggle operation affects only the clicked cell when applicable (used as base for g3=1 rule).
- **state-prediction-p07-h16**: Confirmed that clicking g3=1 toggles itself and left neighbor (e.g., B:1→0 and A:0→1).

## Execution Checklist
1. **Identify clicked cell**: Button B (position 2 in A-I order), glyph g3, value 1.
2. **Check cell value**: Confirmed as 1.
3. **Apply g3=1 rule**: Toggle clicked cell (B) and its left neighbor (A).
   - A (original 0) → 1
   - B (original 1) → 0
   - All other cells remain unchanged.
4. **Clip at boundaries**: A is column 1, no left neighbor for A.
5. **Apply changes simultaneously**: Use original board state for calculation.

## Cautions
- Ensure the rule for g3=1 (toggle self + left) is applied, not the g3=0 rule (which toggles self only).
- Verify boundary clipping (e.g., no left neighbor for column 1).
- Do not trigger chained clicks or modify cells beyond the specified rule.

Current observations and environment feedback always override this skill.