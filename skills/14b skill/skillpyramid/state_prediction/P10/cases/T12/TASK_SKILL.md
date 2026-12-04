# State Prediction for P10 g1 Click

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict the board state after clicking a g1 cell with value 0 in Instance P10, applying glyph-specific transition rules.

## Possible Strategies
Apply the g1 transition rule for 0-value cells, using toggle-cell-value as the base operation while respecting simultaneous updates and boundary clipping.

## Retrieved Lessons
- **toggle-cell-value**: Provides base mechanism for value inversion (0 ↔ 1) when a cell is clicked.
- **state-prediction-p10-h14**: Demonstrates that clicking a g1 cell with value 0 toggles it to 1, with no neighbor effects.
- **state-prediction-p10-h05**: Confirms g1 cells toggle only themselves regardless of value (0 or 1).

## Execution Checklist
1. **Verify clicked cell value is 0**:
   - Original board: `101011110` (A=1, B=0, C=1, D=0, E=1, F=1, G=1, H=1, I=0)
   - Clicked cell D has value 0.

2. **Apply g1 transition rule for 0-value cells**:
   - Use [reuse skill: toggle-cell-value | when: cell value is 0 | provides: toggle to 1].
   - Only the clicked cell (D) is modified.

3. **Update neighboring cells**:
   - No neighboring cells are affected for g1 clicks (confirmed by h14, h05, and h13).

4. **Apply changes simultaneously**:
   - Use original board state (`101011110`) as reference.
   - Flip D from 0 → 1, leaving all other cells unchanged.

## Cautions
- Transition rules for glyphs are inferred from partial observations; ensure no untested neighbor effects are assumed.
- Strictly enforce boundary clipping and simultaneous update constraints.
- This skill assumes the g1 rule applies universally (0 → 1, 1 → 0) based on available evidence.

Current observations and environment feedback always override this skill.

## Reuse Plan
[reuse skill: toggle-cell-value | when: the workflow needs toggle-cell-value | provides: Toggle the value of the clicked cell between 0 and 1]