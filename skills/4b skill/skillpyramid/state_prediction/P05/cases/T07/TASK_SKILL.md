# State Prediction for P05-H07

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predicts the next board state after clicking a glyph-based cell with specific value and neighbor rules.

## Possible Strategies
1. Identify the clicked cell and its glyph.
2. Check the clicked cell's original value (0 or 1).
3. Apply glyph-specific transition rules:
   - For glyph g1: if the cell is 1, flip it to 0 with no neighbor changes.
   - For other glyphs, apply their respective rules (e.g., g2: flip to 0 with no changes; g3: flip to 1 and affect right neighbor).
4. Update all cells simultaneously using the original board state.

## Retrieved Lessons
- **state-transition-rules-g1-g2-g3**: Defines glyph-specific transitions (e.g., g1 flips 1→0 with no neighbors, g3 flips 0→1 and affects right neighbor).
- **state-prediction-p05-h04**: Ensures neighbor effects are applied correctly based on glyph and cell value.

## Execution Checklist
1. **Identify the clicked cell**: Button F (row 2, column 3) has glyph g1.
2. **Check clicked cell value**: Original value is 1.
3. **Apply glyph-specific rules**:
   - For g1 and cell value 1: Flip the clicked cell to 0. No neighbor changes.
4. **Update board state**:
   - Original board: 1 0 1 0 0 1 1 0 1
   - After click: 1 0 1 0 0 0 1 0 1

## Cautions
- Assumes neighbor_table_00_01_10_11 applies to clicked value and original neighbor values.
- No chained clicks or unintended side effects.
- Rules are based on observed patterns; untested cases may require refinement.
- Current observations and environment feedback always override this skill.