# Predict Board State After Click

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict the next board state after clicking a glyph-based button, applying transition rules for the glyph and its neighbors.

## Possible Strategies
1. Identify the glyph of the clicked button.
2. Apply the transition rules for the glyph based on the clicked cell's original value (0 or 1).
3. Update the board state using the original values of the clicked cell and its neighbors.

## Retrieved Lessons
- **Glyph g2 rules**: Clicking a g2 cell flips its value (0 → 1, 1 → 0) and affects no neighbors (self stencil). This is confirmed by the "glyph-driven-state-transition-management" skill and "state-prediction-p06-h09" skill.
- **Neighbor handling**: Neighbors are only affected if specified by the glyph's stencil. For g2, the stencil is "self" (no neighbors), so no changes to adjacent cells.

## Execution Checklist
1. **Identify the clicked cell**: Button A (row 1, column 1) has glyph `g2` and original value 0.
2. **Apply glyph-specific rule**: 
   - Clicking a `g2` cell with value 0 flips it to 1. No neighbors are affected.
3. **Update the board state**:
   - Original state: `001101110` (A=0, B=0, C=1, D=1, E=0, F=1, G=1, H=1, I=0).
   - After flipping A: `101101110`.

## Cautions
- Ensure rules apply to the original board state, handle boundary conditions, and verify neighbor stencil definitions.
- No chained clicks or delayed updates. All changes are applied simultaneously.
- The terminal reward is 1 only if the final board matches the goal; otherwise, it is 0.

Current observations and environment feedback always override this skill.