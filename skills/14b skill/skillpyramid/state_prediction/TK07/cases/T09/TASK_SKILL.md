# Valve Action State Prediction

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict the resulting water levels in four tanks after opening a specified valve, using valve-specific delta vectors based on tank comparisons.

## Possible Strategies
1. Identify the valve (V1, V2, or V3) to be opened
2. Compare the connected tanks to determine the comparison case (HIGH, EQUAL, LOW)
3. Retrieve the corresponding delta vector from lower-level skills
4. Apply the delta vector to all four tanks simultaneously
5. Clamp any negative values to zero

## Retrieved Lessons
- From `valve-action-rules-based-on-tank-comparison`: Delta vectors are valve-specific and depend on the comparison case of connected tanks.
- From `state-prediction-tk07-h02`: For V1 with EQUAL comparison case, delta vector is [+1, +1, 0, -1].
- From `state-prediction-tk07-h06`: Delta application must be simultaneous and negative levels clamped to zero.

## Execution Checklist
1. Confirm valve is V1 (connected to A and B)
2. Verify comparison case is EQUAL (A = B = 3)
3. Apply delta vector [+1, +1, 0, -1] to initial state [3, 3, 4, 9]:
   - A: 3 + 1 = 4
   - B: 3 + 1 = 4
   - C: 4 + 0 = 4
   - D: 9 - 1 = 8
4. Clamp any negative values (none needed here)
5. Return final state [4, 4, 4, 8]

## Cautions
- Delta vectors are specific to valve and comparison case; use only verified rules
- Negative levels must be clamped to zero even if intermediate steps show negatives
- No rules exist for untested comparison cases (e.g., V1 with HIGH/LOW in this skill)

Current observations and environment feedback always override this skill.