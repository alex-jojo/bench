# Predict Glyph g2 Click

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict the board state after clicking a g2 glyph on a 3x3 grid, applying flip rules and neighbor effects based on the glyph's rules.

## Possible Strategies
1. Identify the clicked cell (G) and confirm its glyph is g2.
2. Apply the cell-flip-operation for g2 with original value 0.
3. Compute neighbor updates using the stencil (no neighbors affected for g2).

## Retrieved Lessons
- **cell-flip-operation**: Handles flipping the clicked cell and applying neighbor effects based on the glyph.
- **state-prediction-p10-h08**: Delegates glyph-specific transition rules to cell-flip-operation.
- **state-prediction-p10-h09**: Ensures consistent application of flip rules and neighbor effects.

## Execution Checklist
1. **Locate button G**: Confirm it is at row 3, column 1 (cell G).
2. **Verify glyph**: Confirm it is g2.
3. **Check original value**: Confirm cell G is 0.
4. **Apply cell-flip-operation**:
   - Flip cell G from 0 to 1.
   - No neighbor effects (g2 has no neighbors).
5. **Update board**: Use original state (000110011) for all calculations.
6. **Clip boundaries**: No out-of-bounds neighbors to affect.
7. **Final state**: 000110111.

## Cautions
- **Glyph g2**: No neighbor effects. Only the clicked cell is flipped.
- **Boundary checks**: Ensure no out-of-bounds neighbors are considered.
- **Original state**: Use the board state before the click for all updates.
- **No chained clicks**: Only the clicked cell and its defined neighbors are affected.