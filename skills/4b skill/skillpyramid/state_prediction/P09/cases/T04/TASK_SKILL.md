# Predict G1 Click Board State

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict the board state after clicking a g1 glyph cell with value 1, applying glyph-specific neighbor rules.

## Possible Strategies
1. Confirm the clicked cell is glyph g1 and has value 1.
2. Apply neighbor modifications for g1 and value 1: flip the clicked cell and its right/down neighbors.
3. Clip at boundaries and apply changes simultaneously using the original board state.

## Retrieved Lessons
- **state-prediction-p09-h02**: For g1, when clicked value is 1, flip the clicked cell and its right/down neighbors.
- **state-prediction-p09-h03**: Apply glyph-specific neighbor modifications based on glyph type.
- **cell-flip-base**: Flip the clicked cell's value (0→1 or 1→0) with no neighbor modifications as a base operation.

## Execution Checklist
1. **Identify the clicked cell**: Confirm it is button I (row 3, column 3) with glyph g1.
2. **Check original value**: Confirm the clicked cell's value is 1.
3. **Apply neighbor rules**: 
   - For g1 and value 1, flip the clicked cell and its right/down neighbors.
   - Since I is at the bottom-right corner, right and down neighbors are out of bounds and not modified.
4. **Update board state**: 
   - Flip the clicked cell (I) from 1 to 0.
   - All other cells remain unchanged.

## Cautions
- Ensure neighbor rules are applied to correct cells, respecting boundary conditions.
- Verify the glyph matches g1 and the clicked cell value is 1.
- Boundary conditions must be explicitly checked before neighbor modifications.
- Current observations and environment feedback always override this skill.