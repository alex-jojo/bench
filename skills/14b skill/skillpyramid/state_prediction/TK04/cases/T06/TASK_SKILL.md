# Valve Action Delta Prediction

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict the resulting water levels in four tanks after opening a specified valve, based on predefined delta rules for each valve-comparison case combination.

## Possible Strategies
1. Identify the specified valve (V1, V2, or V3)
2. Compare the assigned tanks for the valve to determine the comparison case (HIGH, EQUAL, LOW)
3. Retrieve the corresponding delta vector from a rule table
4. Apply the delta vector to all four tanks simultaneously
5. Clamp any negative values to zero

## Retrieved Lessons
- From "valve-action-delta-rules-abstraction": The core logic requires identifying the valve, determining the comparison case, retrieving the delta vector, and applying it to all tanks.
- From "state-prediction-tk04-h08": For V3 (C-D) in LOW case (C < D), the delta vector is [1, 0, 1, -1].
- From "state-prediction-tk04-h20": V3's LOW case behavior increases A and C by 1, decreases D by 1, and leaves B unchanged.

## Execution Checklist
1. Confirm the specified valve is V3
2. Compare tanks C (2) and D (3) to determine the comparison case is LOW
3. Apply the delta vector [1, 0, 1, -1] to the initial levels [8, 2, 2, 3]
   - A: 8 + 1 = 9
   - B: 2 + 0 = 2
   - C: 2 + 1 = 3
   - D: 3 + (-1) = 2
4. Verify all resulting levels are non-negative
5. Output the final levels [9, 2, 3, 2]

## Cautions
- Assumes the delta rules are accurate and consistent with the provided evidence
- Does not account for unobserved cases or dynamic changes beyond the specified valve action
- Requires the comparison case to match exactly with the predefined rules

Current observations and environment feedback always override this skill.