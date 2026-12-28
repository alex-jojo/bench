# Glyph-Based State Forecasting for P06

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict the board state after clicking a glyph-driven cell, applying consistent transition rules for g1/g2/g3 based on the clicked cell's value and stencil definitions.

## Possible Strategies
1. Identify the clicked cell's glyph and value
2. Apply glyph-specific transition rules
3. Calculate neighbor updates based on stencil definitions
4. Compute final board state using original values

## Retrieved Lessons
- **g2 rules**: When clicked, the cell flips (0→1, 1→0) and all neighbors (up, down, left, right) are flipped based on their original values (state-prediction-p06-h19)
- **Neighbor handling**: Only valid neighbors (within board boundaries) are considered (state-prediction-p06-h17)
- **Simultaneous updates**: All changes are applied using the original board state before the click (glyph-driven-state-transition-management)

## Execution Checklist
1. **Identify clicked cell**: H (row 3, column 2) with glyph g2 and value 0
2. **Apply g2 transition rules**:
   - Flip H from 0 → 1
   - Flip neighbors based on their original values:
     - Up (E): 0 → 1
     - Left (G): 1 → 0
     - Right (I): 0 → 1
     - Down (none)
3. **Update board state**:
   - Original state: 1 0 0 0 0 0 1 0 0
   - New state: 1 0 0 0 1 0 0 1 1

## Cautions
- Rules depend on exact cell values and stencil definitions
- Ensure board boundaries are respected during neighbor calculations
- Verify that all changes are applied simultaneously using the original state
- No chained clicks or delayed updates