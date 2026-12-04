# Predict Board State After Clicking g1 (0-value) in Instance P05

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict the board state after clicking a g1 glyph cell with value 0 in instance P05, applying glyph-specific transition rules.

## Possible Strategies
Apply the observed rule for g1 glyphs when clicked on 0-value cells: toggle the clicked cell and the cell directly below (if within bounds). Use the original board state for simultaneous updates.

## Retrieved Lessons
- **state-prediction-p05-h12**: Confirms g1 toggles self and cell below when value is 1, but notes 0-value cases are untested.
- **state-prediction-p05-h04**: Observes that clicking g1 on 0 toggles self and cell below (e.g., F→I).
- **state-prediction-p05-h09**: Shows g1 toggles self and cell below for both 0 and 1 values (e.g., B→E, F→I).
- **state-prediction-p05-h18**: Explicitly states g1 toggles self and cell below when value is 0.

## Execution Checklist
1. **Verify the clicked cell's value** is 0 (as per the task instruction).
2. **Identify the glyph** of the clicked cell (g1 for button H).
3. **Apply the rule**: Toggle the clicked cell (H) and the cell directly below (if within bounds). 
   - For H (row 3, column 2), the cell below is out of bounds (row 4), so only toggle H.
4. **Clip changes at board boundaries** (no out-of-bound updates).
5. **Update the board state** using the original values before the click.

## Cautions
- Rules for g1 on 0-value cells are inferred from partial observations (e.g., h04, h09, h18). No explicit confirmation for edge cases like bottom-row clicks.
- Ensure all changes are applied **simultaneously** using the original board state (111010100) to avoid chained effects.
- Do not assume behavior for unobserved scenarios (e.g., g1 on 1-value cells, g2/g3 rules).

Current observations and environment feedback always override this skill.