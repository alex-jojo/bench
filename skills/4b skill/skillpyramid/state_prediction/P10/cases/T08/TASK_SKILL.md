# Predict G2 Click State

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict the board state after clicking a g2 glyph on a 3x3 grid with specific neighbor transition rules.

## Possible Strategies
1. Identify the clicked cell (G) and its glyph (g2).
2. Check the clicked cell's original value (0).
3. Apply g2 transition rules: flip the clicked cell and determine affected neighbors (up and right).
4. Use the neighbor_table_00_01_10_11 to compute neighbor updates based on the clicked cell's value and neighbors' original values.

## Retrieved Lessons
- **cell-flip-operation**: Flips the clicked cell's value (0↔1) and applies neighbor effects based on the glyph's rules. For g2, no neighbors are affected.
- **state-prediction-p10-h08**: Delegates cell-flip operations to ensure consistent application of flip rules and neighbor effects.
- **state-prediction-p10-h09**: Applies state transitions for glyphs g1, g2, and g3 by delegating to the cell-flip-operation skill.

## Execution Checklist
1. **Locate button G** (row 3, column 1) and confirm its glyph is g2.
2. **Check the clicked cell's value** (original value is 0).
3. **Flip the clicked cell** (G) from 0 to 1.
4. **Determine affected neighbors** (up: D, right: H).
5. **Apply neighbor rules** using the neighbor_table_00_01_10_10:
   - For (clicked=0, neighbor=0): neighbor remains 0.
   - For (clicked=0, neighbor=1): neighbor remains 1.
   - For (clicked=1, neighbor=0): neighbor becomes 1.
   - For (clicked=1, neighbor=1): neighbor remains 1.
6. **Update the board** using the original state before the click.

## Cautions
- Ensure neighbor boundaries are respected (clip out-of-bounds neighbors).
- Use the original board values for all calculations.
- Avoid chained clicks and only apply rules for g2 glyphs.
- Verify that no neighbors are affected for g2, as per the cell-flip-operation.