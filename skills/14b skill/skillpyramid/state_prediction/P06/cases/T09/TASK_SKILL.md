# Predict Next Board State for Instance P06

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Board-state-transition-prediction for Instance P06 using glyph-specific rules.

## Possible Strategies
Apply the glyph-specific transition rule for the clicked cell, using its original value and the neighbor_table_00_01_10_11 to determine updated values for the clicked cell and its neighbors.

## Retrieved Lessons
- **state-prediction-p06-h03**: Glyph g1 flips self, right, and down neighbors when clicked on 1. Clips at boundaries.
- **state-prediction-p06-h10**: When right neighbor is out of bounds, g1 flips self and left neighbor instead.
- **state-prediction-p06-h06**: Confirms g1 flips self and right neighbor for value 1.

## Execution Checklist
1. **Identify the clicked cell's glyph and original value**:
   - Button I (row 3, column 3) has glyph **g1** and value **1**.
2. **Apply the rule for glyph g1 when value is 1**:
   - Flip **self** (I), **right** neighbor (non-existent), and **down** neighbor (non-existent).
   - Since right/down neighbors are out of bounds, **only self is flipped**.
3. **Update the board state**:
   - Original board: `0 1 0 1 1 1 0 0 1` (A-I)
   - Flip I (1 → 0).
   - New board: `0 1 0 1 1 1 0 0 0`.

## Cautions
- Assumes no chained clicks; applies changes simultaneously using original board state.
- Boundary clipping: Neighbors outside the grid are ignored.
- Conflicting rules from different skills may require prioritization based on evidence strength.

Current observations and environment feedback always override this skill.