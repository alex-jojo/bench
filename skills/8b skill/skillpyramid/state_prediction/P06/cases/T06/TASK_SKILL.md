# Predict Board State After G2 Click

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict the board state after clicking a g2 glyph button with value-dependent neighbor interactions, using the original board state for simultaneous updates.

## Possible Strategies
1. Identify the glyph type of the clicked cell (g2)
2. Confirm the clicked cell's value (1) before the click
3. Apply g2 glyph rules for value=1: flip cell, up, and left neighbors
4. Handle boundary conditions for edge cells
5. Compute new board state using original values

## Retrieved Lessons
- **cell-flipping-with-glyph-value-neighbor-interaction**: Handles value-dependent neighbor interactions for g1/g2/g3 glyphs
- **state-prediction-p06-h17**: Demonstrates g2 glyph transition logic for P06 instance
- **state-prediction-p06-h04**: Uses reusable logic for glyph-specific flipping rules

## Execution Checklist
1. **Verify Glyph**: Confirm clicked cell (C) has glyph g2
2. **Check Value**: Confirm clicked cell value is 1 (before click)
3. **Apply Rules**:
   - Flip clicked cell (C) from 1 → 0
   - Flip left neighbor (B) from 1 → 0
   - Ignore up neighbor (out of bounds)
4. **Boundary Handling**: No right or down neighbors for cell C
5. **Simultaneous Update**: Apply changes using original board state (011111100)

## Cautions
- Same glyph (g2) can have different effects based on clicked cell value
- All updates must use original board state values
- Neighbor interactions require checking multiple value combinations
- Edge cells may have fewer neighbors to flip

Current observations and environment feedback always override this skill.