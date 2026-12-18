# Predict Board State After Click

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict the board state after applying glyph-specific transition rules to a clicked cell, considering value-dependent neighbor interactions.

## Possible Strategies
1. Identify the clicked cell's glyph (g1, g2, g3) and its value before the click.
2. Apply glyph-specific rules to determine which cells (including neighbors) are flipped.
3. Use the original board state to calculate simultaneous updates.
4. Generate the new board state based on the applied rules.

## Retrieved Lessons
- **cell-flipping-with-glyph-value-neighbor-interaction**: Core operation for value-dependent neighbor interactions.
- **state-prediction-p06-h17**: Specific application of cell flipping with glyph-value logic.
- **state-prediction-p06-h01**: Transition rules for glyphs g1/g2/g3.

## Execution Checklist
1. **Locate Clicked Cell**: Confirm the clicked cell is E (row 2, column 2) with glyph g1.
2. **Verify Initial Value**: Ensure the clicked cell's value is 1 (as given in the task instruction).
3. **Apply g1 Rules**: 
   - For g1 with value 1, flip the clicked cell (E), right neighbor (F), and down neighbor (H).
4. **Simultaneous Updates**: Apply changes based on the original board state (100010110).
5. **Generate New State**: 
   - E (1 → 0), F (0 → 1), H (1 → 0).
   - Final board state: 100001100.

## Cautions
- Ensure all updates are based on the original board state to avoid chained effects.
- Verify neighbor interactions strictly follow glyph-specific rules.
- Handle boundary conditions (e.g., edge cells) by ignoring out-of-bounds neighbors.

Current observations and environment feedback always override this skill.