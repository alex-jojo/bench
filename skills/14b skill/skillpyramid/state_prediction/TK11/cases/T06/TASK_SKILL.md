# Valve Action State Prediction

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict the final water levels after opening a specified valve, using predefined delta vectors based on comparison cases (HIGH/LOW/EQUAL) between connected tanks.

## Possible Strategies
1. Identify the valve's assigned tanks (V1: A-B, V2: B-C, V3: C-D)
2. Determine the comparison case (HIGH, LOW, EQUAL) based on the before state
3. Retrieve the delta vector for the valve-case combination from the rule table
4. Apply the delta vector to all four tanks simultaneously
5. Clamp any negative tank levels to zero

## Retrieved Lessons
- **valve-comparison-delta-application**: Provides the logic for applying delta vectors and clamping negative values to zero.
- **state-prediction-tk11-h01**: Defines delta vectors for V1 (EQUAL, LOW, HIGH), V2 (HIGH), and V3 (HIGH). Notably, for V3's HIGH case, the delta is [0, -1, -1, 0].
- **state-prediction-tk11-h06**: Confirms the V3 HIGH delta [0, -1, -1, 0] from trajectory H06, but does not provide rules for V3's LOW case.

## Execution Checklist
1. Confirm the valve is V3 and the comparison case is LOW (C < D)
2. Retrieve the delta vector for V3's LOW case from the rule table
3. Apply the delta vector to all four tanks simultaneously
4. Clamp any resulting negative values to zero

## Cautions
- The rule table must be consulted for the exact delta vector for V3's LOW case, as it is not explicitly documented in retrieved skills.
- Assumes the rule table includes all required valve-case combinations.
- If the rule table is unavailable, this skill cannot proceed.

Current observations and environment feedback always override this skill.