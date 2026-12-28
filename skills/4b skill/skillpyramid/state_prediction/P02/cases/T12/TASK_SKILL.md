# Predict G3 Click State

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict the board state after clicking a g3 glyph on a 3x3 grid, considering the clicked cell's value and neighbor transitions.

## Possible Strategies
1. Identify the clicked cell's glyph (g3) and value (1).
2. Apply the transition rules for g3: flip the clicked cell and its right neighbor if the clicked cell is 1.
3. Update the board state using the original values before the click.

## Retrieved Lessons
- **Glyph g3**: When clicked, the cell flips (0→1 or 1→0). If the clicked cell is 1, the right neighbor is flipped (as observed in step 1 of state-prediction-p02-h03).
- **Neighbor rules**: Neighbors are updated based on the clicked cell's value and stencil (right neighbor for g3).

## Execution Checklist
1. **Locate the clicked cell**: G (row 3, column 1) with value 1.
2. **Apply g3 rules**: 
   - Flip G from 1 → 0.
   - Flip right neighbor H (row 3, column 2) from 1 → 0.
3. **Update board state**: Use original values (before click) for all changes.
4. **Resulting state**: A=1, B=0, C=1, D=0, E=0, F=1, G=0, H=0, I=0 → "101001000".

## Cautions
- Assumes rules apply as described in the observed trajectory.
- No intermediate rewards or chained clicks.
- Boundary effects (e.g., no down neighbor for G) are respected.