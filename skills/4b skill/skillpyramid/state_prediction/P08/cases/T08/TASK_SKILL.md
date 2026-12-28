# Predict Board After g1 Click

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict the board state after clicking a 'g1' glyph on cell E (row 2, column 2) with the clicked cell value 0.

## Possible Strategies
1. Identify the glyph of the clicked cell (g1).
2. Retrieve transition rules for 'g1' with clicked value 0.
3. Apply the rules to the board state.

## Retrieved Lessons
- **Cell Flip Atomic**: Flips the clicked cell's value (0↔1) without modifying neighbors.
- **Button Click Transition Rules**: Clicking a cell with glyph g1, g2, or g3 flips its value and does not affect neighbors.
- **State-Transition Rules for g1/g2/g3**: Clicking a cell with glyph X (g1/g2/g3) flips its value (0 → 1 or 1 → 0) and no neighbors are affected.

## Execution Checklist
1. **Confirm the clicked cell's glyph**: Cell E has glyph g1.
2. **Check the clicked cell's value**: The clicked cell (E) is 0.
3. **Apply the flip rule**: Flip the clicked cell (E) from 0 to 1.
4. **Leave all other cells unchanged**: Neighbors (D, F, B, G) remain at their original values.

## Cautions
- Ensure the transition rules are applied correctly to the original board state before any changes.
- Verify that the clicked cell's value is 0 before applying the rules.
- No neighbor-based rules or stencils are applied, as per the rules provided.

Current observations and environment feedback always override this skill.