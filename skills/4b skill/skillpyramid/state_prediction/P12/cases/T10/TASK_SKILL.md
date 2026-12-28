# State Prediction for Glyph g3 on Cell H

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict the board state after clicking glyph g3 on cell H (row 3, column 2) with initial value 0, applying glyph-specific transition rules and neighbor effects.

## Possible Strategies
1. Identify the clicked cell's glyph (g3) and its original value (0).
2. Apply the core flip operation to toggle the clicked cell's value.
3. Determine affected neighbors based on the glyph's stencil (left and down).
4. Use the neighbor_table_00_01_10_11 to compute neighbor updates based on original values.

## Retrieved Lessons
- **cell-flip-base**: Core flip operation toggles the clicked cell's value.
- **state-prediction-p12-h09**: Glyph g3 flips the clicked cell only; neighbor rules depend on stencil.
- **state-prediction-p12-h11**: Glyph g3 affects left and down neighbors when value is 1.

## Execution Checklist
1. **Confirm clicked cell**: H (row 3, column 2) is glyph g3 with value 0.
2. **Apply core flip**: Toggle H from 0 → 1.
3. **Determine neighbors**:
   - Left neighbor: G (row 3, column 1) with value 0.
   - Down neighbor: Out of bounds (ignored).
4. **Apply neighbor rules**:
   - For (clicked=0, neighbor=0): Neighbor remains 0 (from neighbor_table_00).
   - No other neighbors affected.

## Cautions
- Stencil boundaries may clip neighbors (down neighbor is ignored).
- Neighbor_table_00_01_10_11 depends on original values before click.
- Glyph-specific rules (e.g., g3) may have unique neighbor effects not covered by base operations.

Current observations and environment feedback always override this skill.