# Board State Prediction for P01

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict the next board state after clicking a specific cell with known glyph and value for instance P01.

## Possible Strategies
Apply glyph-specific transition rules to clicked cell and neighbors using original board state, flipping values based on neighbor_table entries.

## Retrieved Lessons
- **state-prediction-p01-h16**: Provides glyph-specific transition rules for g1, g2, g3. For g3, clicking a 1-value cell flips itself and the neighbor in the direction away from the edge.
- **state-prediction-p01-h11**: Contains instance-specific patterns for P01 board prediction. For g3, clicking a 1-value cell flips itself and the left neighbor (when on the right edge).
- **state-prediction-p01-h03**: Confirms that clicking a g3 cell with value 1 flips itself and its left neighbor.

## Execution Checklist
1. **Identify the clicked cell**: Button C (row 1, column 3) with glyph g3 and value 1.
2. **Apply g3 transition rule for value 1**: 
   - Flip the clicked cell (C) from 1 → 0.
   - Flip the left neighbor (B) from 0 → 1 (since C is on the right edge).
3. **Clip at board boundaries**: No right neighbor for C (column 3), so only left neighbor (B) is affected.
4. **Apply changes simultaneously**: Use original board state (001100111) to calculate new values.
5. **Construct final board state**: 
   - A: 0 (unchanged)
   - B: 1 (flipped from 0)
   - C: 0 (flipped from 1)
   - D: 1 (unchanged)
   - E: 0 (unchanged)
   - F: 0 (unchanged)
   - G: 1 (unchanged)
   - H: 1 (unchanged)
   - I: 1 (unchanged)

## Cautions
- Rules for g3 when clicked as 1 are inferred from edge cases (rightmost column). Behavior for middle columns is untested.
- Ensure all changes are applied using the original board state to avoid chained reactions.
- No neighbor effects for non-edge positions (e.g., column 2) are confirmed by available data.

Current observations and environment feedback always override this skill.