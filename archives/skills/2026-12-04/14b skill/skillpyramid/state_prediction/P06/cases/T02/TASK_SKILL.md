# Board Prediction for g1 Click (Value 1)

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
State prediction for a 3x3 grid after clicking a g1 cell with value 1, applying glyph-specific transition rules.

## Possible Strategies
Apply glyph-specific transition rules based on the clicked cell's value (1), using original board state for simultaneous updates. For g1 cells with value 1, flip the clicked cell and its right neighbor to 0.

## Retrieved Lessons
- **state-prediction-p06-h03**: Confirmed that clicking a g1 cell with value 1 flips itself and the right neighbor to 0.
- **state-prediction-p06-h18**: Emphasized simultaneous updates using the original board state.
- **state-prediction-p06-h11**: Clarified boundary conditions for right neighbor flips.

## Execution Checklist
1. **Verify clicked cell value**: Confirm the clicked cell (E) has value 1 before the click.
2. **Apply g1 rule for value 1**: 
   - Flip the clicked cell (E) to 0.
   - Flip the right neighbor (F) to 0 if within bounds.
3. **Clip changes at boundaries**: If the right neighbor is out of bounds (e.g., column 3), no change occurs for that neighbor.
4. **Update board state**: Apply all changes simultaneously using the original board state.

## Cautions
- Do not assume rules beyond the provided context (e.g., g1 behavior for value 0 is not relevant here).
- Ensure all changes are applied to the original board state to avoid chained updates.
- Boundary checks are critical: column 3 has no right neighbor, so no change occurs for that position.

Current observations and environment feedback always override this skill.