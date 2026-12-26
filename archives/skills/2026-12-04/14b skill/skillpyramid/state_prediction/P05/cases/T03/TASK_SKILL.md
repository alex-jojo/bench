# Predict Next Board State

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict the board state after a single click on a specified cell, using glyph-specific transition rules.

## Possible Strategies
Apply glyph-specific transition rules based on clicked cell's value, using original board state to compute simultaneous changes.

## Retrieved Lessons
- **state-prediction-p05-h12**: Confirmed that g3 cells with value 1 toggle themselves and the cell to the right (if within bounds). For rightmost column cells like I, only the clicked cell toggles.
- **state-prediction-p05-h09**: Validates that g3 rules apply consistently regardless of cell position, with boundary clipping.
- **state-prediction-p05-h02**: Emphasizes checking the cell's value before applying rules and clipping changes at board boundaries.

## Execution Checklist
1. **Identify the clicked cell** (I) and its **glyph** (g3) and **value** (1).
2. **Apply the g3 transition rule**:
   - Since the value is **1**, toggle the cell itself (I) and the cell to the right (if within bounds).
   - Cell I is in column 3 (rightmost), so only toggle I.
3. **Update the board state**:
   - Original state: `001110111` (A=0, B=0, C=1, D=1, E=1, F=0, G=1, H=1, I=1).
   - Toggle I from 1 → 0.
   - No other cells are affected due to boundary clipping.
4. **Compute new board state**: `001110110`.

## Cautions
- Assumes no chained clicks or additional rules beyond those explicitly documented.
- Boundary clipping must be strictly enforced (e.g., no out-of-bounds toggles).
- Rules are based on observed patterns; untested scenarios (e.g., g3 with value 0) may require further validation.

Current observations and environment feedback always override this skill.