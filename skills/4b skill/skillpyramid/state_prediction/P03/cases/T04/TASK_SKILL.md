# Predict G3 Click State

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict the board state after clicking a g3 glyph cell with value 0, applying transition rules to the clicked cell and its neighbors.

## Possible Strategies
1. Identify the clicked cell (D) and confirm its value is 0.
2. Apply g3 transition rules: flip the clicked cell (0 → 1) and leave up and right neighbors unchanged.
3. Update the board state using the original values and neighbor_table_00_01_10_11.

## Retrieved Lessons
- **cell-value-flip**: Flip the clicked cell's value (0 ↔ 1) independently of its glyph or neighbors.
- **state-prediction-p03-h20**: Apply glyph-specific rules for g3, flipping the clicked cell and leaving up/right neighbors unchanged.
- **neighbor_table_00_01_10_11**: Use original values for neighbor calculations.

## Execution Checklist
1. **Locate cell D**: Row 2, column 1. Original value: 0.
2. **Confirm glyph**: g3.
3. **Apply g3 rules**: 
   - Flip cell D from 0 → 1.
   - Leave up (A) and right (E) neighbors unchanged.
4. **Update board**: 
   - New value for D: 1.
   - Other cells remain the same.
5. **Generate new state**: 111111101.

## Cautions
- Ensure neighbor boundaries are respected (no out-of-bounds modifications).
- Avoid chained clicks; apply changes simultaneously using original board values.
- Use the original board state for all calculations, not the updated one.
- The final board state is 111111101 after the click.