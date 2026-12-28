# Glyph g3 Click Transition

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict board state transitions when clicking glyph g3 on a 3x3 grid with a 0 value cell.

## Possible Strategies
1. Identify the clicked cell (B) and confirm its glyph is g3
2. Apply transition rules for g3 when the clicked cell is 0
3. Compute neighbor updates based on stencil patterns
4. Apply changes simultaneously using original board state

## Retrieved Lessons
- For glyph g3, clicking a 0 value cell affects neighbors according to transition rules
- Neighbor updates use the neighbor_table_00_01_10_11 pattern
- Stencils define affected neighbors (e.g., down_right affects lower and right cells)

## Execution Checklist
1. Confirm clicked cell is B (row 1, column 2)
2. Verify glyph is g3
3. Check clicked cell value is 0
4. Apply g3 transition rules:
   - Clicked cell (B) flips from 0 to 1
   - Neighbors (A, C, D, F, I) update based on neighbor_table_00_01_10_11
   - Use original board values for calculation
   - Clip at boundaries (no cells outside 1-3 rows/columns)
   - Keep every other cell unchanged

## Cautions
- Assumes correct glyph rules for g3
- Boundary conditions may require clipping
- No chained clicks are triggered
- Final state must match the terminal reward criteria