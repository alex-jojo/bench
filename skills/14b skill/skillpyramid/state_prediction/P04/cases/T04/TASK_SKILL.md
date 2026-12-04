# Predict Board State for Instance P04

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict the board state after a single click operation on a specific cell with known glyph and value in instance P04.

## Possible Strategies
Apply glyph-specific transition rules based on clicked cell's value (0/1), using original board state to compute simultaneous changes across neighboring cells.

## Retrieved Lessons
- **state-prediction-p04-h13**: Confirms g3 toggles itself and left neighbor when clicked (validated for value 0).
- **state-prediction-p04-h08**: Confirms g3 toggles self and left neighbor (validated for both 0 and 1 values).
- **state-prediction-p04-h19**: Confirms g3 toggles self and left neighbor when clicked on 0.

## Execution Checklist
1. **Identify clicked cell**: Button C (row 1, column 3) with glyph g3 and value 0.
2. **Apply glyph-specific rule**: 
   - For **g3** with value **0**, toggle the clicked cell (C) and its left neighbor (B).
   - **Original values**: B=0, C=0.
   - **After toggle**: B=1, C=1.
3. **Maintain other cells unchanged**: A, D, E, F, G, H, I remain as in original state.
4. **Construct new board state**: Combine updated and unchanged cells.

## Cautions
- Must use original board state for all calculations (no chained effects).
- Boundary clipping required (e.g., leftmost column cells only toggle themselves).
- Rules are value-dependent (0 vs 1) for same glyph.
- No evidence for g3 behavior when clicked on 1; assume rule applies only to 0 based on observations.

Current observations and environment feedback always override this skill.