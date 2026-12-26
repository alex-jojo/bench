# Board State Transition Predictor

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict the board state after clicking a specific cell in a 3x3 grid puzzle with glyph-based transition rules.

## Possible Strategies
Identify the clicked cell's glyph and value, apply the corresponding transition rule to the cell and its neighbors, and compute the new board state using simultaneous updates.

## Retrieved Lessons
- **state-prediction-p01-h18**: Confirms that clicking a g2 cell always flips the clicked cell and its right neighbor (if within bounds), regardless of the original value.
- **state-prediction-p01-h16**: Provides evidence that g2 cells flip themselves and their right neighbor when clicked, with boundary checks.

## Execution Checklist
1. **Locate the clicked cell**: Button E is at row 2, column 2 (index 4 in the state_order "ABCDEFGHI").
2. **Determine glyph and value**: Button E has glyph g2 and original value 1.
3. **Apply transition rule for g2**: 
   - Flip the clicked cell (E) from 1 → 0.
   - Flip the right neighbor (F) from 1 → 0 (column 3 exists, so valid).
4. **Compute new board state**: 
   - Original board: 0 1 1 0 1 1 0 1 1
   - After update: 0 1 1 0 0 0 0 1 1

## Cautions
- Rules for g2 are well-defined in this context, but other glyphs (g1, g3) may have different rules not tested here.
- Ensure boundary checks: For column 3, no right neighbor exists.

Current observations and environment feedback always override this skill.