# Valve Comparison Rule Application

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict the resulting water levels after opening a specified valve based on pre-defined delta vectors derived from tank comparisons.

## Possible Strategies
1. Identify the target valve (V1/V2/V3) and its assigned tanks
2. Compare the left and right tanks of the valve's domain
3. Retrieve the delta vector for the valve and comparison case
4. Apply the delta vector to all four tanks simultaneously
5. Clamp negative values to zero

## Retrieved Lessons
- Delta vectors are determined by the comparison between assigned tanks (HIGH/EQUAL/LOW)
- V3 affects tanks C and D, with delta vectors derived from the trajectory's steps
- Comparison cases directly influence the delta vector application

## Execution Checklist
1. Confirm valve specification (V1/V2/V3) from the action parameter
2. Identify valve's assigned tanks:
   - V1: A-B
   - V2: B-C
   - V3: C-D
3. Compare the assigned tanks' values:
   - HIGH: left > right
   - EQUAL: left = right
   - LOW: left < right
4. Apply the corresponding delta vector:
   - For V3 with EQUAL comparison: [1, 0, 0, 0] (based on trajectory H12)
5. Calculate new levels:
   - new_A = max(0, before_A + delta_A)
   - new_B = max(0, before_B + delta_B)
   - new_C = max(0, before_C + delta_C)
   - new_D = max(0, before_D + delta_D)

## Cautions
- Delta vectors depend on the specific rules provided in the trajectory
- This skill assumes the comparison case directly determines the delta vector
- Always verify delta vectors against the provided rule table
- The example pattern for V3 with EQUAL comparison is illustrative
- Current observations and environment feedback always override this skill