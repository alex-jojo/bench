# Predict G1 Click State

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict the board state after clicking a g1 glyph on a 3x3 grid with specific initial conditions.

## Possible Strategies
1. Identify the clicked cell's position and value.
2. Apply g1 transition rules based on the clicked cell's value (0 or 1).
3. Update the board state using the original values and neighbor_table entries.

## Retrieved Lessons
- **g1 Rule**: When a cell with glyph g1 is clicked, it flips (0 ↔ 1). If the cell is 0, it affects the right neighbor (as per state-prediction-p04-h03).
- **Neighbor Updates**: Use neighbor_table_00_01_10_11 for (clicked, neighbor) pairs. For g1 and clicked=0, the right neighbor is toggled.
- **Grid Positioning**: G is row 3, column 1 (position 7 in A-B-C-D-E-F-G-H-I order).

## Execution Checklist
1. **Identify Clicked Cell**: G (row 3, column 1) is g1 with value 0.
2. **Apply g1 Rule**: Flip G from 0 → 1. Since the cell is 0, affect the right neighbor (H).
3. **Update Neighbors**: 
   - Original values: G=0, H=0.
   - After flip: G=1, H=1 (as per neighbor_table_00_01_10_11 for (0,0) → 1).
4. **Final Board State**: 
   - A=0, B=1, C=0, D=0, E=1, F=1, G=1, H=1, I=0 → "010011110".

## Cautions
- Ensure neighbor_table is correctly applied for (clicked=0, neighbor=0/1) pairs.
- Verify grid boundaries (G is on the edge, so right neighbor H exists).
- Confirm that g1 rules for 0 and 1 are applied consistently.