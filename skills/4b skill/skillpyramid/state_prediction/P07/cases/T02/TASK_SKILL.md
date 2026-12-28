# Button Click Transition Rules for Glyph g2

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict the board state after clicking a glyph-based button, considering cell value and neighbor interactions.

## Possible Strategies
1. Identify the clicked cell's glyph (g2) and value (0).
2. Apply the base-cell-flip rule to toggle the clicked cell's state.
3. Apply glyph-specific neighbor rules for g2 based on the original cell value.

## Retrieved Lessons
- **Base-cell-flip**: Toggles the clicked cell's state (0 ↔ 1) without affecting neighbors.
- **Glyph-specific rules for g2**: When the clicked cell is 0, the right neighbor is flipped if it is 1.

## Execution Checklist
1. **Identify the clicked cell**: Button A (row 1, column 1) with glyph g2.
2. **Check the clicked cell's value**: 0.
3. **Apply base-cell-flip**: Flip the clicked cell from 0 to 1.
4. **Check neighbor interactions**: 
   - The right neighbor (B) is 1. Since the clicked cell is 0, flip B to 0.
5. **Apply changes simultaneously**: Use the original board state for all calculations.

## Cautions
- Rules apply independently of the goal.
- Boundary checks: Clip at board edges, but neighbors are unaffected.
- The final board state is "101100100" after the click.