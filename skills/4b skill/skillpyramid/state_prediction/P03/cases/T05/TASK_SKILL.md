# Predict Glyph g1 Click

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict the board state after clicking a g1 glyph cell with value 1, applying transition rules for neighbors based on original values.

## Possible Strategies
1. Identify the glyph of the clicked cell (g1) and its original value (1).
2. Apply the transition rules for g1 glyph when clicked cell is 1.
3. Update the clicked cell and its neighbors using the original board state.

## Retrieved Lessons
- **cell-value-flip**: Flips the clicked cell's value (0 ↔ 1).
- **state-prediction-p03-h20**: Defines neighbor updates for g1 glyph when clicked cell is 1.
- **state-prediction-p03-h08**: Specifies that g1 cells toggle value (0 ↔ 1) regardless of current state.

## Execution Checklist
1. **Locate the clicked cell**: Button B (row 1, column 2) with glyph g1.
2. **Check clicked cell value**: Original value is 1.
3. **Apply g1 transition rules**:
   - Clicked cell (B) flips from 1 → 0.
   - Left neighbor (A) and right neighbor (C) are updated based on original values:
     - A (original 1) → 0 (from neighbor_table 11 → 0).
     - C (original 1) → 0 (from neighbor_table 11 → 0).
   - Down neighbor (D) remains unchanged (original 1 → 1).
4. **Update board state**:
   - A: 0, B: 0, C: 0, D: 1, E: 0, F: 1, G: 1, H: 1, I: 0.

## Cautions
- Transition rules depend on original state, not post-click values.
- Neighbor updates are simultaneous and based on original board state.
- Ensure no chained clicks or boundary violations.
- Verify that neighbor changes match glyph-specific rules.