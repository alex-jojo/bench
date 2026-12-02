# Predict Board State After G1 Click

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict the board state after clicking a g1 glyph cell using glyph-specific transition rules and the original board state.

## Possible Strategies
1. Verify the clicked cell's value (0/1) before transition
2. Apply g1 transition rule for 1-state cell
3. Calculate affected cells (self and neighbors)
4. Generate new board state with simultaneous updates

## Retrieved Lessons
- **cell-toggle-rule**: Toggles a cell's value (0 ↔ 1) without affecting neighbors
- **state-prediction-p01-h09**: g1/g3 state-specific toggling with no neighbor effects
- **state-prediction-p01-h12**: Glyph transition rules for g1/g2/g3 with state-specific behavior

## Execution Checklist
1. **Identify glyph**: Confirm clicked cell is g1 (button A)
2. **Check value**: Verify clicked cell value is 1 (from "clicked cell value: 1")
3. **Apply rule**: 
   - For g1, if value is 0 → apply cell-toggle-rule (toggle to 1)
   - For g1, if value is 1 → no change (rule not observed)
4. **Simultaneous update**: Apply changes using original board state "111011010"
5. **Boundary check**: No left/right cells for column 1, so no neighbor effects

## Cautions
- Assumes transition rules apply to original state only
- No evidence for neighbor interactions with g1 when value is 1
- Requires accurate neighbor identification for potential future expansions

Current observations and environment feedback always override this skill.