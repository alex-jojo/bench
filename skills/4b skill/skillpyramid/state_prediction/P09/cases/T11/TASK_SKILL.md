# Predict Glyph g1 Click

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict the board state after clicking a g1 glyph cell with value 0, applying glyph-specific neighbor rules.

## Possible Strategies
1. Identify the clicked cell (D) and its value (0).
2. Apply g1 rules for value 0: flip the clicked cell and its right neighbor.
3. Update neighbors using the original board state and neighbor_table rules.

## Retrieved Lessons
- **cell-flip-base**: Core toggling of the clicked cell.
- **state-prediction-p09-h02**: Glyph-specific neighbor modifications for g1.
- **state-prediction-p09-h07**: Handling g1/g2 glyphs with base toggling.

## Execution Checklist
1. **Identify clicked cell**: D (row 2, column 1) with value 0.
2. **Flip clicked cell**: D (0 → 1).
3. **Apply g1 rules for value 0**: 
   - Flip right neighbor (E) from 1 → 0.
   - Down neighbor (G) remains unchanged (0 → 0).
4. **Update board state**: 
   - Original board: 1 0 1 0 1 1 0 1 1.
   - After click: 1 0 1 1 0 1 0 1 1.

## Cautions
- Ensure neighbor_table is applied to original values before updates.
- Clip at boundaries and avoid chained clicks.
- Verify neighbor modifications match glyph-specific rules.