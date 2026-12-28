# Predict Glyph Effect

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict the board state after clicking a cell with glyph g3 and original value 1, following the transition rules for glyph g3.

## Possible Strategies
1. Identify the clicked cell (C) and its glyph (g3).
2. Check the clicked cell's original value (1) and apply the flip (0 ↔ 1).
3. Apply neighbor modifications for glyph g3, which affects up and left neighbors.
4. Use the original board state to compute neighbor updates based on the neighbor_table_00_01_10_11.

## Retrieved Lessons
- **flip-cell**: Flips the clicked cell and applies neighbor modifications based on the glyph and original state.
- **state-prediction-p01-h19**: Applies glyph-specific rules for cell toggling and neighbor modifications.
- **state-prediction-p01-h12**: Uses flip-cell for core flipping logic and ensures neighbor modifications follow glyph rules.

## Execution Checklist
1. **Locate the clicked cell**: Button C (row 1, column 3) with glyph g3.
2. **Check original value**: Clicked cell value is 1 → flip to 0.
3. **Apply flip-cell rules**:
   - Clicked cell (C) becomes 0.
   - For glyph g3, check up and left neighbors:
     - Up neighbor (out of bounds) → ignored.
     - Left neighbor (B, original value 1).
4. **Determine neighbor updates**:
   - For (clicked=1, neighbor=1), use neighbor_table_00_01_10_11 → neighbor becomes 0.
5. **Update board**:
   - C: 0
   - B: 0
   - Other cells remain unchanged.

## Cautions
- Clip at board boundaries; ignore out-of-bounds neighbors.
- No chained clicks; apply all changes simultaneously.
- Verify neighbor modifications match the neighbor_table_00_01_10_11 based on original values.
- Current observations and environment feedback always override this skill.