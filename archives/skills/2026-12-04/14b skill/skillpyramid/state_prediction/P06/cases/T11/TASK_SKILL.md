# Board State Prediction for Instance P06

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict the board state after a click on a specific cell with known glyph and value in instance P06.

## Possible Strategies
Apply glyph-specific transition rules to the clicked cell and its neighbors based on the cell's pre-click value (0 or 1), using original board state for simultaneous updates.

## Retrieved Lessons
- **state-prediction-p06-h03**: Contextual understanding of glyph-based transition rules, particularly for g1 (flips self and right neighbor when value is 1).
- **state-prediction-p06-h11**: Pattern recognition for board state transformations, confirming g1 toggles self and right neighbor regardless of value.
- **state-prediction-p06-h18**: Glyph-value interaction analysis for g1, confirming toggling self and right neighbor for both 0 and 1 values.

## Execution Checklist
1. **Identify the clicked cell's glyph and pre-click value**:
   - Clicked cell: G (row 3, column 1), glyph g1, value 1.
2. **Apply glyph-specific transition rule for g1 with value 1**:
   - Toggle the clicked cell (G) from 1 → 0.
   - Toggle the right neighbor (H) from 1 → 0.
3. **Clip changes at board boundaries**:
   - G is column 1, so right neighbor H (column 2) is valid.
4. **Update the board state**:
   - Original board: 011011110 (A-I).
   - After changes: G (7th position) becomes 0, H (8th position) becomes 0.
   - New board: 011011000.

## Cautions
- Transition rules may differ for 0/1 values even within same glyph.
- Updates must be applied simultaneously to original state.
- Boundary clipping required for edge cells (e.g., column 3 has no right neighbor).
- No chained click effects allowed.

Current observations and environment feedback always override this skill.