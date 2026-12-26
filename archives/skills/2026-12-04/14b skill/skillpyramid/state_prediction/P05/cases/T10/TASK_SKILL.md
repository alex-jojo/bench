# State Prediction for Instance P05: g1 Click on 0-Value Cell

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict the board state after clicking a g1 glyph cell with value 0 in Instance P05, applying glyph-specific transition rules.

## Possible Strategies
Apply the observed rule for g1 glyphs when clicked on 0-value cells: toggle the clicked cell and the cell directly below (if within bounds). Use the original board state for simultaneous computation.

## Retrieved Lessons
- **state-prediction-p05-h12**: Confirmed that g1 cells toggled themselves and the cell below when clicked on 1, but untested for 0. 
- **state-prediction-p05-h04**: Observed that clicking g1 on 0 toggles the cell and the cell below.
- **state-prediction-p05-h18**: Confirmed that clicking g1 on 0 toggles the cell and the cell below.

## Execution Checklist
1. **Identify the clicked cell**: Button B (row 1, column 2), glyph g1, value 0.
2. **Apply g1 transition rule for 0**: Toggle B (self) and E (directly below).
3. **Clip changes at board boundaries**: E is within bounds (row 2, column 2).
4. **Update board state** using original values before the click:
   - Original board: `100001100` → A=1, B=0, C=0, D=0, E=0, F=1, G=1, H=0, I=0
   - Toggle B (0→1) and E (0→1)
5. **Final board state**: `110011100` (A=1, B=1, C=0, D=0, E=1, F=1, G=1, H=0, I=0)

## Cautions
- Rules for g1 on 0 are derived from limited observations and may not generalize to all edge cases.
- Ensure simultaneous updates using the original board state to avoid chained effects.
- No other glyphs or rules are affected in this specific scenario.

Current observations and environment feedback always override this skill.