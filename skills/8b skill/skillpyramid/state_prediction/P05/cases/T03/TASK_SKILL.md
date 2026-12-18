# Board State Prediction for g3 Click (Value 1)

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict the board state after clicking a g3 glyph cell with value 1 in the P05 benchmark, following deterministic transition rules.

## Possible Strategies
1. **Identify Glyph and Value**: Confirm the clicked cell (I) has glyph g3 and value 1.
2. **Apply g3 Rule**: For g3 with value 1, flip the cell and its right neighbor (if within bounds).
3. **Boundary Check**: Since cell I is in the rightmost column (column 3), it has no right neighbor.
4. **Simultaneous Update**: Flip only the clicked cell (I) from 1 to 0, leaving other cells unchanged.

## Retrieved Lessons
- **board-transition-rules-g1-g2-g3**: For g3 with value 1, flip the cell and its right neighbor (if exists). Edge cells with no right neighbor only flip themselves.

## Execution Checklist
- **Verify Clicked Cell**: Confirm action "I" corresponds to glyph g3 and value 1.
- **Check Neighbors**: Determine if right neighbor exists (cell I has none).
- **Flip Cell**: Change I from 1 to 0.
- **Final State**: Ensure all other cells (A-H) remain unchanged.

## Cautions
- **Boundary Handling**: Edge cells (like I) with no right neighbor only flip themselves.
- **No Chained Effects**: Updates are applied simultaneously using the original board state.
- **No Intermediate Rewards**: Success is only confirmed by matching the terminal reward.

Current observations and environment feedback always override this skill.