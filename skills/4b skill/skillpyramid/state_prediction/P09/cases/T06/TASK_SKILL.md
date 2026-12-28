# Predict G2 Click Board State

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict the board state after clicking glyph g2 on cell C (row 1, column 3) with initial value 0.

## Possible Strategies
1. Identify the clicked cell (C) and its glyph (g2).
2. Check the clicked cell's original value (0).
3. Apply glyph-specific neighbor modifications based on the value and original neighbor states.
4. Update the board state using simultaneous changes from the original board.

## Retrieved Lessons
- **cell-flip-base**: Flips the clicked cell's value (0→1 or 1→0) with no neighbor modifications.
- **state-prediction-p09-h03**: Applies glyph-specific neighbor modifications for g2. If clicked value is 1, flip up and left neighbors. If clicked value is 0, flip left and down neighbors.
- **neighbor_table_00_01_10_11**: Uses (clicked, neighbor) pairs to determine final neighbor values.

## Execution Checklist
1. **Identify clicked cell**: C (row 1, column 3) with glyph g2 and value 0.
2. **Flip clicked cell**: Change value from 0 → 1.
3. **Apply neighbor modifications**:
   - **Left neighbor (B)**: Original value 0 → (clicked 0, neighbor 0) → 1.
   - **Down neighbor (D)**: Original value 1 → (clicked 0, neighbor 1) → 1.
4. **Update board state**:
   - A: 0
   - B: 1
   - C: 1
   - D: 1
   - E: 0
   - F: 1
   - G: 0
   - H: 1
   - I: 0

## Cautions
- Assumes neighbor_table_00_01_10_11 applies to g2 glyph.
- Validates that neighbor modifications are based on clicked value and original neighbor state.
- Boundary checks ensure no out-of-bounds neighbors are modified.