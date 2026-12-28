# State Prediction for P05-H07

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predicts the next board state after clicking a glyph on a specific cell, applying glyph-specific transition rules.

## Possible Strategies
1. Identify the clicked cell's value and glyph.
2. Apply glyph-specific transition rules to determine cell and neighbor changes.
3. Update the board state simultaneously using the original values.

## Retrieved Lessons
- **state-transition-rules-g1-g2-g3**: Defines glyph-specific rules for cell flips and neighbor modifications.
- **state-prediction-p05-h04**: Ensures consistent state application across all cells.

## Execution Checklist
1. **Locate the clicked cell**: Button B (row 1, column 2) has glyph g1 and original value 0.
2. **Apply g1 rules**: 
   - Clicked cell (B) flips from 0 → 1.
   - Down neighbor (E) flips from 0 → 1.
3. **Update board state**: 
   - Original state: 1 0 0 0 0 1 1 0 0.
   - After changes: 1 1 0 0 1 1 1 0 0.
   - Resulting state: "110011100".

## Cautions
- Stencil definitions and neighbor_table specifics must align with glyph rules.
- Rules apply independently of the goal and remaining clicks.
- Clip at board boundaries and avoid unintended side effects.