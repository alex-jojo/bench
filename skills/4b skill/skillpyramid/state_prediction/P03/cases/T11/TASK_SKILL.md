# Predict Board After Clicking g1

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict the board state after clicking a g1 glyph cell with original value 1, applying glyph-specific neighbor rules.

## Possible Strategies
1. Identify the clicked cell (H) and its glyph (g1).
2. Check the clicked cell's original value (1).
3. Apply the g1 glyph's transition rule: flip the clicked cell's value and modify left/right neighbors based on original state.

## Retrieved Lessons
- **cell-value-flip**: Flip the clicked cell's value (0 ↔ 1) independently of neighbors.
- **state-prediction-p03-h20**: For g1, when clicked is 1, set left and right neighbors to 0/1 based on original state.

## Execution Checklist
1. **Identify the clicked cell**: H (row 3, column 2) with glyph g1.
2. **Check original value**: H is 1.
3. **Apply glyph-specific rules**:
   - Flip H from 1 → 0.
   - Set left neighbor (G) to 0 (original 1 → 0).
   - Set right neighbor (I) to 1 (original 1 → 1).
4. **Update board state**:
   - A:1, B:1, C:1, D:0, E:1, F:0, G:0, H:0, I:1.

## Cautions
- Ensure board boundaries are respected (no out-of-range neighbors).
- Neighbors are calculated using the original board state before the click.
- No chained clicks or boundary violations.
- The final board state is "111010001".