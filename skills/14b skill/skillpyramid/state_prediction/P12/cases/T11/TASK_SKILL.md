# Predict Board State After Clicking g3 (Value 1)

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict the board state after clicking a g3 cell with value 1 on instance P12 (3x3 grid), applying glyph-specific transition rules and ensuring simultaneous updates.

## Possible Strategies
1. Identify the clicked cell (G) and its glyph (g3)
2. Confirm the pre-click value (1) from the initial observation
3. Apply the universal cell-value-flip operation to toggle the clicked cell
4. Apply glyph-specific rules for g3 (no neighbor changes)
5. Construct the final board state using original values and computed changes

## Retrieved Lessons
- **cell-value-flip**: Provides atomic toggle operation for the clicked cell (G)
- **state-prediction-p12-h09**: Confirms g3 has no neighbor changes regardless of pre-click value
- **state-prediction-p12-h06**: Clarifies boundary clipping and simultaneous update requirements

## Execution Checklist
1. **Verify clicked cell identity**: Button G (row 3, column 1) with glyph g3
2. **Confirm pre-click value**: 1 (from initial observation)
3. **Toggle clicked cell**: Use [reuse skill: cell-value-flip] to change G from 1 → 0
4. **Apply g3 transition rules**: No neighbor changes (based on h09 evidence)
5. **Construct final board**:
   - Original state: 1 0 1 1 0 0 1 1 1 (A-I)
   - Update G (position 7) from 1 → 0
   - Leave all other cells unchanged
   - Final state: 1 0 1 1 0 0 0 1 1

## Cautions
- **Rule consistency**: Conflicting rules in some retrieved skills (e.g., h06 suggests g3 might affect neighbors when value=1). However, h09's evidence explicitly shows no neighbor changes for g3 clicks, which takes precedence for this instance.
- **No chained effects**: Ensure all changes are applied simultaneously using original board state.
- **Boundary clipping**: No neighbor updates beyond grid edges (e.g., no down neighbor for row 3).

Current observations and environment feedback always override this skill.