# Predict Next State for Instance P06 (g1 Click)

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
State prediction for board transitions in instance P06 when clicking a g1 cell with value 0

## Possible Strategies
1. Identify the clicked cell's glyph (g1) and value (0)
2. Apply the g1 transition rule for value 0: flip self and right neighbor
3. Clip changes at board boundaries (no down neighbor for row 3)
4. Apply changes simultaneously using original values

## Retrieved Lessons
- From **state-prediction-p06-h03**: 
  - g1 clicked on 0 flips self and right neighbor
  - Evidence: Step 3 (click G, g1, value=0) flipped G and H
- From **state-prediction-p06-h10**:
  - g1 clicked on 1 flips self and right (or left if out of bounds)
- From **state-prediction-p06-h04**:
  - g1 clicked on 0 flips self, right, and down (but this conflicts with h03 evidence)

## Execution Checklist
1. **Identify clicked cell**: G (row 3, column 1) with value 0
2. **Apply g1 rule for 0**:
   - Flip G (self) from 0 → 1
   - Flip H (right neighbor) from 0 → 1
   - No down neighbor (row 4 does not exist)
3. **Maintain original values for all other cells**
4. **Construct new board state**:
   - Original: 111001001
   - After flip: G=1, H=1
   - Final: 111001111

## Cautions
- Conflicting rules exist in retrieved skills for g1 (some suggest flipping down neighbor when clicked on 0)
- Always use the most specific evidence from **state-prediction-p06-h03** for g1 rules
- Boundary clipping must be strictly enforced (no out-of-bounds neighbors)
- No intermediate rewards or chained clicks are allowed

Current observations and environment feedback always override this skill.