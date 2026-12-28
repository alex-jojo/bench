# Predict G2 Click Board State

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict the board state after clicking glyph g2 on cell C (row 1, column 3) with the initial state 101111001.

## Possible Strategies
1. Identify the clicked cell (C) with glyph g2 and value 1.
2. Apply glyph-specific rules for g2: flip the clicked cell and its neighbors based on the original values.
3. Use neighbor_table rules to determine neighbor modifications.

## Retrieved Lessons
- **state-prediction-p09-h03**: Applies glyph-specific neighbor modifications for g2. When clicked value is 1, flip up and left neighbors.
- **state-prediction-p09-h07**: Handles g2 glyph clicks by delegating to base cell-flip with no neighbor modifications, but overrides with glyph-specific rules.
- **state-prediction-p09-h02**: Manages neighbor modifications for g1, but g2 rules differ.

## Execution Checklist
1. **Identify the clicked cell**: C (row 1, column 3) with glyph g2 and value 1.
2. **Flip the clicked cell**: Original value 1 → new value 0.
3. **Apply neighbor modifications**:
   - **Up neighbor (invalid)**: No action.
   - **Left neighbor (B)**: Original value 0 → new value 1.
   - **Down neighbor (F)**: Original value 1 → new value 0 (per g2 rules for value 1).
4. **Update the board state** using original values before the click.

## Cautions
- Ensure neighbor_table rules are applied to original values, not modified ones.
- Maintain simultaneous update logic to avoid chained clicks.
- Verify that the final board state matches expected glyph-specific transitions.