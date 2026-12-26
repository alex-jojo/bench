# Predict Board State After Clicking g3 Cell

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict the board state after clicking a g3 cell with value 0 in instance P04.

## Possible Strategies
Apply glyph-specific transition rules based on cell value, calculate simultaneous changes using original board state, and clip at boundaries.

## Retrieved Lessons
- **state-prediction-p04-h19**: When a g3 cell is 0 before the click, it flips to 1 and its left neighbor (if exists) also flips. No evidence for g3 when clicked on 1.
- **state-prediction-p04-h08**: g3 toggles the clicked cell and its left neighbor (if within bounds). Boundary behavior: leftmost column only toggles itself.

## Execution Checklist
1. **Identify clicked cell**: Button A (row 1, column 1), glyph g3, value 0.
2. **Apply glyph rule**: 
   - For g3 with value 0: Toggle the clicked cell (A) and its left neighbor (if exists).
   - Since A is in column 1, no left neighbor exists.
3. **Update original board state**:
   - Original state: `0 1 0 1 1 0 0 1 0` (A-I)
   - Toggle A from 0 → 1.
   - No other cells are affected.
4. **Clip at boundaries**: No out-of-bounds changes.
5. **Generate final state**: `1 1 0 1 1 0 0 1 0` → `110110010`.

## Cautions
- Transition rules for g3 when clicked on 1 are untested.
- No chained clicks or intermediate rewards; changes apply simultaneously to the original state.
- Always verify the clicked cell's value before applying rules.

Current observations and environment feedback always override this skill.