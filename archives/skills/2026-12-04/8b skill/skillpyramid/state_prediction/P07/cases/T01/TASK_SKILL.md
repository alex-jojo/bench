# Predict Board State After Click

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predicts the board state after clicking a cell with a specific glyph and initial value, applying glyph-specific transition rules to neighbors using the original board state.

## Possible Strategies
1. Verify the clicked cell's initial value (0/1) using the provided board state
2. Toggle the clicked cell's state using the toggle-cell-state skill
3. Apply glyph-specific transition rules to affected neighbors based on the glyph type and initial value
4. Maintain unchanged cells outside the transition scope

## Retrieved Lessons
- **toggle-cell-state**: Flips the clicked cell's value (0 ↔ 1) without affecting neighbors
- **state-prediction-p07-h08**: Applies glyph-specific rules for g1/g2/g3 cells
- **state-prediction-p07-h06**: Defines g2 transition rules for value 0 (toggle right neighbor) and value 1 (toggle right and down neighbors)

## Execution Checklist
- **Verify Initial Value**: Confirm clicked cell H has value 0 (from board state 000011101)
- **Toggle Clicked Cell**: Apply toggle-cell-state to H (0 → 1)
- **Apply Glyph Rules**: Since H is g2 with value 0, toggle the cell to the right (I) from 1 → 0
- **Maintain Other Cells**: Keep A-D, E-F-G unchanged
- **Simultaneous Update**: Apply all changes based on original board state before the click

## Cautions
- Transition rules depend on glyph type and initial cell value
- Changes apply to the original board state only
- Ensure boundary clipping for out-of-bounds neighbors (e.g., no cell to the right of I)
- Do not trigger chained clicks or intermediate rewards

Current observations and environment feedback always override this skill.