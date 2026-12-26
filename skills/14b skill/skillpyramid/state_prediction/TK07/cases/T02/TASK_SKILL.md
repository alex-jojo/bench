# Valve Action Prediction for V3-High Case

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict the resulting tank levels [A, B, C, D] after opening valve V3 when tanks C and D show a HIGH (C > D) comparison.

## Possible Strategies
1. Identify valve V3 and confirm it connects tanks C and D
2. Verify the HIGH comparison (C > D) from the initial state
3. Apply the V3-HIGH delta vector from lower-level skills
4. Clamp any negative values to zero after applying changes

## Retrieved Lessons
- From `valve-action-rules-based-on-tank-comparison`: Delta vectors are valve-specific and must match the comparison case (HIGH, EQUAL, LOW)
- From `state-prediction-tk07-h04`: V3-HIGH delta is [+1, -1, +1, 0] (A+1, B-1, C+1, D+0)
- From `valve-action-prediction-schema`: All tank changes must be applied simultaneously with zero-boundary checks

## Execution Checklist
1. Confirm initial state [A, B, C, D] = [5, 0, 8, 7]
2. Verify comparison case for V3 (C=8 > D=7 → HIGH)
3. Apply delta vector [A+1, B-1, C+1, D+0]
   - A: 5 + 1 = 6
   - B: 0 - 1 = -1 → clamped to 0
   - C: 8 + 1 = 9
   - D: 7 + 0 = 7
4. Final state: [6, 0, 9, 7]

## Cautions
- This solution assumes the V3-HIGH delta vector [+1, -1, +1, 0] from trajectory H04 is universally applicable
- No evidence exists for alternative V3-HIGH behaviors in other trajectories
- Negative levels must be explicitly clamped to zero as per rules

Current observations and environment feedback always override this skill.