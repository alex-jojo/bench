# Button Click Transition Rules for Glyph g3

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict the board state after clicking a glyph g3 button, applying transition rules based on the clicked cell's value and neighbor interactions.

## Possible Strategies
1. Identify the clicked cell (B) and its value (1).
2. Retrieve glyph g3 transition rules.
3. Identify affected neighbors of B.
4. Apply neighbor_table_00_01_10_11 based on (clicked=1, neighbor values).
5. Update board state with new values.

## Retrieved Lessons
- **state-prediction-p07-h13**: Glyph-specific rules for g3, where clicking a 1 affects neighbors.
- **base-cell-flip**: Toggling logic for the clicked cell.
- **state-prediction-p07-h04**: Transition mechanics for glyph-based clicks.

## Execution Checklist
1. **Confirm clicked cell (B)**: Row 1, column 2, value 1.
2. **Apply glyph g3 rules**: 
   - Clicked cell (B) flips from 1 → 0.
   - Left neighbor (A) flips from 0 → 1.
   - Right neighbor (C) remains 0 (no flip).
3. **Update board state**: 
   - A: 1, B: 0, C: 0, D: 1, E: 0, F: 1, G: 0, H: 1, I: 0.
   - New board state: "100101010".

## Cautions
- Ensure neighbor stencil matches the glyph's defined pattern.
- Verify neighbor_table_00_01_10_11 applies to (clicked=1) scenarios.
- Boundary checks: Clip at edges, but neighbors are unaffected.
- No chained clicks; apply changes simultaneously using the original board.