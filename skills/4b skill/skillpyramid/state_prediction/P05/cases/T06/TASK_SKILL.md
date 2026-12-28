# Predict G3 Click

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict the board state after clicking a g3 glyph on cell D (row 2, column 1) with an initial board state of "001111011".

## Possible Strategies
1. Identify the clicked cell (D) and confirm its glyph (g3).
2. Check the clicked cell's value (1).
3. Apply transition rules for g3 when the cell is 1.
4. Update the clicked cell and its neighbors using the rules.
5. Generate the new board state.

## Retrieved Lessons
- **state-transition-rules-g1-g2-g3**: Defines glyph-specific transitions for g3. When the cell is 1, it flips to 0 with no neighbor changes.
- **state-prediction-p05-h05**: Provides specific examples for g3. When the cell is 1, the right neighbor is flipped if it was 0.

## Execution Checklist
1. **Locate the clicked cell**: D (row 2, column 1) has glyph g3.
2. **Check clicked cell value**: D is 1.
3. **Apply g3 rules for value 1**:
   - Flip D from 1 to 0.
   - No neighbor changes (per core rules).
4. **Update board state**:
   - Original board: 001111011.
   - After click: D becomes 0, E remains 1.
   - New board: 001011011.

## Cautions
- Rules for g3 may vary based on the clicked cell's value and neighbor configurations.
- Ensure neighbor boundaries are respected (no out-of-bounds flips).
- Current observations and environment feedback always override this skill.