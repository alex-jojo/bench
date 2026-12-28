# Predict Glyph g3 Click

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict the board state after clicking a g3 glyph on a 3x3 grid, considering glyph-specific rules for cell flipping and neighbor interactions.

## Possible Strategies
1. Identify the clicked cell (C) and its value (1).
2. Apply g3 transition rules: flip the clicked cell to 0 and toggle left and right neighbors.
3. Use the original board state to compute neighbor updates based on the neighbor_table.

## Retrieved Lessons
- **g3 rules**: When a cell with glyph g3 is clicked and its value is 1, it flips to 0 and affects left and right neighbors (state-prediction-p04-h03).
- **Neighbor interaction**: Neighbors are toggled based on their original values and the clicked cell's value (state-prediction-p04-h05).

## Execution Checklist
1. **Identify the clicked cell**: C (row 1, column 3) with value 1.
2. **Apply g3 rules**:
   - Clicked cell (C) flips from 1 → 0.
   - Left neighbor (B) flips from 0 → 1.
   - Right neighbor (D) flips from 0 → 1.
3. **Update board state**:
   - Original board: A=1, B=0, C=1, D=0, E=0, F=1, G=1, H=0, I=1.
   - After update: A=1, B=1, C=0, D=1, E=0, F=1, G=1, H=0, I=1.
   - Final board: "110101101".

## Cautions
- Ensure neighbor boundaries are respected (e.g., edge cells have fewer neighbors).
- Verify that the clicked cell's value is correctly checked before applying transitions.
- Use the original board state for all updates to avoid chained clicks.