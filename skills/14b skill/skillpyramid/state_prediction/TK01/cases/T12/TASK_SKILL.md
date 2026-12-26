# Valve Action State Prediction

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict water levels in tanks A, B, C, D after opening a specified valve (V1, V2, or V3) based on tank comparison states (HIGH, LOW, EQUAL) and predefined delta vectors.

## Possible Strategies
1. Identify the valve being opened (V1, V2, or V3)
2. Compare the assigned tanks for the valve:
   - V1: A vs. B
   - V2: B vs. C
   - V3: C vs. D
3. Classify the comparison as HIGH (left > right), LOW (left < right), or EQUAL
4. Retrieve the delta vector for the valve and comparison case from the rule table
5. Apply the delta vector to all four tanks simultaneously, clamping negative values to zero

## Retrieved Lessons
- From `valve-action-rule-application-based-on-tank-comparisons`: The procedural schema for applying delta vectors based on tank comparisons and valve assignments.
- From `state-prediction-tk01-h04`: For V3 in EQUAL case, the delta vector is [0, 0, 0, +1], increasing D by 1 while leaving others unchanged.
- From `state-prediction-tk01-h06`: Confirms V3 in EQUAL case increases D by 1.

## Execution Checklist
1. **Identify Valve**: The action is V3, assigned to tanks C and D.
2. **Determine Comparison Case**: C = D (both are 2), so comparison is EQUAL.
3. **Retrieve Delta Vector**: For V3 in EQUAL case, the delta vector is [0, 0, 0, +1].
4. **Apply Delta Vector**:
   - A: 3 + 0 = 3
   - B: 8 + 0 = 8
   - C: 2 + 0 = 2
   - D: 2 + 1 = 3
5. **Clamp Negative Values**: All results are non-negative, so no changes needed.

## Cautions
- Requires access to a rule table mapping valve-comparison-case pairs to delta vectors.
- Assumes comparison cases are explicitly defined for each valve.
- Must handle negative level clamping to zero if any delta results in a negative value.

Current observations and environment feedback always override this skill.