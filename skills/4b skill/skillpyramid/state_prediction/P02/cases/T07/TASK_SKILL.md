# Predict Board State After Clicking Glyph g3 on Cell B

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict the board state after clicking glyph g3 on cell B (row 1, column 2) when the clicked cell's value is 1.

## Possible Strategies
1. Identify the glyph of the clicked cell (g3).
2. Check the clicked cell's value (1).
3. Apply the transition rule for glyph g3: flip the clicked cell's value and leave neighbors unchanged.
4. Update the board state using the original values before the click.

## Retrieved Lessons
- **Glyph g3**: Flips the clicked cell's value (0→1 or 1→0) and leaves neighbors unchanged (state-prediction-p02-h07).
- **Neighbor Table**: For g3, no neighbors are affected (state-prediction-p02-h12).
- **Boundary Handling**: Clip at board edges and apply changes simultaneously using the original board state (state-prediction-p02-h03).

## Execution Checklist
1. **Locate cell B**: Row 1, column 2. Original value: 1.
2. **Confirm glyph**: g3.
3. **Check value**: 1.
4. **Apply rule**: Flip cell B from 1→0. No neighbors are affected.
5. **Update board**: Use original values (A=0, B=1, C=1, D=1, E=0, F=1, G=0, H=1, I=1) to compute new state.

## Cautions
- Ensure stencil boundaries are respected (no out-of-bounds neighbors).
- Verify neighbor_table entries match (clicked, neighbor) pairs.
- Clip at board edges if neighbors are outside the board.
- The rule for g3 is consistent across all retrieved skills: flip the clicked cell and leave neighbors unchanged.

Current observations and environment feedback always override this skill.