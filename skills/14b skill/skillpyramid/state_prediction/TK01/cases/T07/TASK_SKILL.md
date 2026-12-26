# Valve Action State Prediction

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict the resulting water levels in tanks A, B, C, D after opening a specified valve, based on tank comparison states (HIGH, LOW, EQUAL) and valve-specific delta vectors.

## Possible Strategies
1. Identify the valve (V1, V2, or V3) and its assigned tanks
2. Compare the levels of the assigned tanks to determine the comparison case (HIGH, LOW, EQUAL)
3. Retrieve the delta vector for the valve-comparison case pair
4. Apply the delta vector to all four tanks simultaneously
5. Clamp any negative values to zero

## Retrieved Lessons
- From **valve-action-rule-application-based-on-tank-comparisons**: The procedural schema for evaluating tank comparisons and applying delta vectors to all four tanks.
- From **state-prediction-tk01-h06**: V1 in EQUAL case has delta [0, +1, 0, 0] (e.g., increases B by 1).
- From **state-prediction-tk01-h15**: V1 in HIGH case increases A and C by 1 each, but EQUAL case is untested.
- From **state-prediction-tk01-h17**: V1 in HIGH case has delta [1, 0, 1, 0], but EQUAL case is untested.

## Execution Checklist
1. **Identify the valve**: V1 is assigned to tanks A and B.
2. **Determine comparison case**: 
   - Tanks A and B are both 6 → EQUAL.
3. **Retrieve delta vector**: 
   - From **state-prediction-tk01-h06**, V1 in EQUAL case has delta [0, +1, 0, 0].
4. **Apply delta vector**:
   - A: 6 + 0 = 6
   - B: 6 + 1 = 7
   - C: 4 + 0 = 4
   - D: 7 + 0 = 7
5. **Clamp negative values**: All values are non-negative.

## Cautions
- Delta vectors are valve/comparison-case specific and must be retrieved from a rule table (not explicitly provided here).
- Some valve-comparison cases (e.g., V1 in EQUAL) have limited empirical evidence; rely on tested rules when available.
- Negative levels must be clamped to zero as per the benchmark rules.

Current observations and environment feedback always override this skill.