# Valve Action Prediction for Water Levels

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
State prediction for water tank levels after opening a valve based on comparison cases and predefined delta vectors.

## Possible Strategies
1. Identify the valve's assigned tanks (V1: A-B, V2: B-C, V3: C-D)
2. Compare the initial levels of the assigned tanks to determine the comparison case (HIGH, EQUAL, LOW)
3. Retrieve the delta vector for the specific valve/comparison case from the rule table
4. Apply the delta vector to all four tanks simultaneously
5. Clamp any negative values to zero

## Retrieved Lessons
- From **state-prediction-tk09-h13**: V3 (C-D) in LOW comparison case uses delta [-1, 0, 0, +1], confirmed by examples like [8,7,2,6] → [7,7,2,7]
- From **state-prediction-tk09-h04**: V3 (C-D) in LOW comparison case decreases A by 1 and increases D by 1
- From **state-prediction-tk09-h09**: V3 (C < D) decreases A by 1 and increases D by 1, consistent with the delta [-1, 0, 0, +1]

## Execution Checklist
1. Confirm valve assignment: V3 operates on tanks C and D
2. Verify comparison case: C (1) < D (5) → LOW
3. Apply delta vector [-1, 0, 0, +1] to all tanks:
   - A: 4 + (-1) = 3
   - B: 5 + 0 = 5
   - C: 1 + 0 = 1
   - D: 5 + 1 = 6
4. Clamp any negative values to zero (not needed here)

## Cautions
- Assumes the rule table is available and accurate for the given valve/comparison case
- Does not account for untested scenarios (e.g., EQUAL or HIGH cases for V3)
- Requires simultaneous application of all deltas in the vector

Current observations and environment feedback always override this skill.