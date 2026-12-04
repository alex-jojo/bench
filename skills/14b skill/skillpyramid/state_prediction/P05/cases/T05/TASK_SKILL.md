# Glyph-State Transition Prediction for Instance P05

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict board state changes after clicking a specific glyph in Instance P05, using glyph-specific transition rules.

## Possible Strategies
Apply glyph-specific transition rules to the original board state, considering the clicked cell's value (0/1) and its neighbors.

## Retrieved Lessons
- **state-prediction-p05-h12** (Glyph g1 toggles self and cell below when value is 1; unknown for 0, but some evidence suggests same behavior)
- **state-prediction-p05-h04** (g1 toggles self and cell below for 0; g2 toggles self regardless of value; g3 toggles self and right neighbor regardless of value)
- **state-prediction-p05-h18** (g1 toggles self and cell below for 0; g2 toggles self regardless of value; g3 toggles self and right neighbor for 1)
- **state-prediction-p05-h09** (g1 toggles self and cell below for 1; g2 toggles self only; g3 toggles self and right neighbor for 1)

## Execution Checklist
1. **Identify the clicked cell** (B in this case) and its **glyph** (g1) and **value** (0).
2. **Apply the glyph-specific rule**:
   - **g1 with value 0**: Toggle the clicked cell (B) and the cell directly below (E).
3. **Clip changes at board boundaries** (no out-of-bounds toggles).
4. **Update the board state simultaneously** using the original state before the click.

## Cautions
- Rules for **g1** and **g3** when clicked on **0** are partially untested, but majority evidence suggests toggling self and neighbor.
- **g2** rules are consistent (toggles self only), but edge cases (e.g., board boundaries) are untested.
- All changes are applied **simultaneously** using the original state; do not chain clicks or update the board incrementally.

Current observations and environment feedback always override this skill.