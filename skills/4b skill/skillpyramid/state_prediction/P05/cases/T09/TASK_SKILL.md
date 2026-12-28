# State Prediction for P05-H07

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Applies glyph-specific state transitions for g3 when clicked cell is 0, updating the board state according to defined rules and neighbor effects.

## Possible Strategies
1. Identify the glyph of the clicked cell (g3) and confirm the clicked cell value (0).
2. Apply g3 transition rules for 0-value click: flip the clicked cell to 1 and affect specified neighbors.
3. Use neighbor_table_00_01_10_11 to determine final values of affected neighbors based on original values.

## Retrieved Lessons
- **state-transition-rules-g1-g2-g3**: Defines glyph-specific transitions for g3, including neighbor effects.
- **state-prediction-p05-h04**: Ensures consistent application of rules for g1/g2/g3.

## Execution Checklist
1. **Locate button E (row 2, column 2)**: Confirm glyph is g3 and clicked cell value is 0.
2. **Apply g3 transition rules**:
   - Clicked cell (E) flips from 0 → 1.
   - Affected neighbors: B (up), D (left), F (right), H (down).
3. **Update neighbors using neighbor_table_00_01_10_11**:
   - For (clicked=0, neighbor=0): neighbor becomes 1.
   - All affected neighbors (B, D, F, H) are flipped to 1.
4. **Compute new board state**:
   - Original: 1 0 1 0 0 0 1 0 1
   - After update: 1 1 1 1 1 1 1 1 1

## Cautions
- Requires exact neighbor_table entries for g3 and 0-value clicks.
- Board boundaries must be respected; no unintended side effects.
- Rules are based on observed patterns; untested cases may require refinement.
- Current observations and environment feedback always override this skill.