# Board State Prediction for P02

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict the board state after clicking a g1 cell with value 1 on a 3x3 grid, applying glyph-specific transition rules.

## Possible Strategies
1. Identify the clicked cell's glyph (g1) and its value (1)
2. Apply the g1 transition rule for value 1: flip the clicked cell and its down neighbor (if in bounds)
3. Update the board state using original values, clipping at boundaries

## Retrieved Lessons
- **state-prediction-p02-h03**: Confirmed that g1 with value 1 flips self and down neighbor (e.g., clicking A flips A and D)
- **state-prediction-p02-h12**: Confirmed that g1 with value 1 flips self and down neighbor (e.g., clicking F flips F and I)
- **state-prediction-p02-h01**: Noted ambiguity in g1 rules but provided consistent examples of down neighbor flipping

## Execution Checklist
1. **Parse initial board state**: "100010110" → [A=1, B=0, C=0, D=0, E=1, F=0, G=1, H=1, I=0]
2. **Identify clicked cell**: A (row 1, column 1) with glyph g1 and value 1
3. **Apply g1 rule for value 1**:
   - Flip **A** (1 → 0)
   - Flip **D** (down neighbor, row 2, column 1) (0 → 1)
4. **Clip at boundaries**: No other neighbors affected (no cell above A)
5. **Generate final board state**: [0, 0, 0, 1, 1, 0, 1, 1, 0] → "000110110"

## Cautions
- Rules for g1 are position-dependent (e.g., edge cases may behave differently)
- No evidence for g1 clicked on 0 or g3/g2 clicked on 0
- Always use original values for simultaneous updates; avoid chained clicks

Current observations and environment feedback always override this skill.