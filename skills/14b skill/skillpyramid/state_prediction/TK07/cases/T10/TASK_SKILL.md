# Valve Action State Prediction

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict the resulting levels of four tanks after opening a specified valve, using predefined delta vectors based on tank comparisons.

## Possible Strategies
1. Identify the valve (V1, V2, or V3) and its connected tanks
2. Compare the connected tanks to determine the comparison case (HIGH, EQUAL, LOW)
3. Retrieve the delta vector for the valve-comparison case from lower-level skills
4. Apply the delta vector to all four tanks simultaneously
5. Clamp any negative values to zero

## Retrieved Lessons
- **valve-action-rules-based-on-tank-comparison**: Provides schema for delta application based on valve and comparison case
- **state-prediction-tk07-h06**: Confirms V1 LOW case results in [0, -1, 0, 0] delta vector
- **valve-action-prediction-framework**: Defines procedural flow for retrieving and applying delta vectors

## Execution Checklist
1. Confirm valve is V1 (connected to tanks A and B)
2. Verify comparison case is LOW (A < B)
3. Apply delta vector [0, -1, 0, 0] to initial state [2, 4, 3, 6]
4. Calculate new levels: [2+0, 4-1, 3+0, 6+0] = [2, 3, 3, 6]
5. Clamp any negative values (none needed here)

## Cautions
- Assumes delta vectors are correctly defined for all comparison cases
- Does not handle invalid input states (e.g., negative levels)
- Requires access to lower-level skills for delta vectors
- Does not account for untested comparison cases (e.g., EQUAL for V1)

Current observations and environment feedback always override this skill.