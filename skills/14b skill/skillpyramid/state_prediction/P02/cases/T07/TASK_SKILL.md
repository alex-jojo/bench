# Board State Prediction for P02

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict the board state after clicking a specific button with known glyph and pre-click value using observed transition rules.

## Possible Strategies
1. Identify the clicked cell's glyph and value
2. Apply the glyph-specific transition rule based on pre-click value
3. Simultaneously update the clicked cell and affected neighbors using original values
4. Clip updates at board boundaries

## Retrieved Lessons
- **state-prediction-p02-h13** establishes that g3 with value 1 flips the clicked cell and its down neighbor (if exists), or right neighbor if no down neighbor.
- **state-prediction-p02-h07** provides evidence that g3 with value 1 affects the right neighbor when in the bottom row.
- **state-prediction-p02-h12** confirms g3 with value 0 only flips itself.

## Execution Checklist
1. **Identify clicked cell**: Button B (row 1, column 2) with glyph g3 and value 1
2. **Apply g3 rule for value 1**: 
   - Flip clicked cell (B) from 1→0
   - Flip down neighbor (E) from 0→1 (row 2, column 2 exists)
3. **Clip boundaries**: No clipping needed for E (valid cell)
4. **Update board state**:
   - Original: 0 1 1 | 1 0 1 | 0 1 1
   - New:     0 0 1 | 1 1 1 | 0 1 1
5. **Generate result**: "001111011"

## Cautions
- Only applies to g3 with value 1 (observed behavior)
- Assumes no chained clicks or additional rules
- Boundary clipping applies if down/right neighbor doesn't exist
- Unresolved cases (g3 with value 0) are not tested

Current observations and environment feedback always override this skill.