# State-Transition Rules for Glyph g1 Click

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict the next board state after clicking a glyph g1 cell, considering its value and neighbor transitions.

## Possible Strategies
1. Identify the clicked cell's glyph (g1) and its current value (1).
2. Apply the g1 transition rules: flip the clicked cell and its directly below neighbor.
3. Use the original board state to compute all changes simultaneously.

## Retrieved Lessons
- **Glyph g1**: When clicked, flip the cell and its directly below neighbor (state-prediction-p02-h12, state-prediction-p02-h20).
- **Neighbor Table**: For g1, (clicked=1, neighbor=1) → neighbor becomes 0 (state-prediction-p02-h12).
- **Board State Transformation**: Apply changes using the original board values (state-prediction-p02-h15).

## Execution Checklist
1. **Locate the clicked cell**: Button A (row 1, column 1) has glyph g1.
2. **Check clicked cell value**: The clicked cell (A) is 1.
3. **Apply g1 transition rules**:
   - Flip the clicked cell (A) from 1 → 0.
   - Flip the directly below neighbor (D) from 1 → 0.
4. **Clip at boundaries**: No cells below A (row 1) exist, so only A is flipped.
5. **Generate new board state**: Use original values to compute changes.

## Cautions
- **Boundary Effects**: Ensure no out-of-bounds neighbors are affected.
- **Neighbor Stencils**: Only apply "down" stencil for g1.
- **Simultaneous Updates**: All changes must use the original board state before the click.

Current observations and environment feedback always override this skill.