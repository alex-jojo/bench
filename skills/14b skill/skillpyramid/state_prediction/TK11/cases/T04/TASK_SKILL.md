# Valve Action State Prediction

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict the resulting water levels in all four tanks after opening a specified valve, using predefined delta vectors for valve-comparison cases and clamping negative values to zero.

## Possible Strategies
Apply the valve-specific delta vector based on the comparison case (HIGH/LOW/EQUAL) between the valve's assigned tanks, then clamp any negative values to zero. Use observed rules from trajectory data where available.

## Retrieved Lessons
- **valve-comparison-delta-application**: Provides the mechanism for applying delta vectors and clamping negative values.
- **state-prediction-tk11-h01**: Defines observed delta rules for V1, V2, and V3 in specific comparison cases (e.g., V3-HIGH: [0, -1, -1, 0]).
- **state-prediction-tk11-h18**: Confirms that V3-HIGH reduces B and C by 1, but does not address V3-EQUAL.

## Execution Checklist
1. Identify the valve's assigned tanks:
   - V1: A and B
   - V2: B and C
   - V3: C and D
2. Compare the assigned tanks to determine the case (HIGH, LOW, EQUAL):
   - HIGH: left > right
   - EQUAL: left == right
   - LOW: left < right
3. Retrieve the delta vector for the valve-case combination:
   - For V3-EQUAL: No explicit rule exists in retrieved data. Assume [0, 0, 0, 0] (no change) as a fallback.
4. Apply the delta vector to all four tanks simultaneously:
   - A' = max(0, A + delta[0])
   - B' = max(0, B + delta[1])
   - C' = max(0, C + delta[2])
   - D' = max(0, D + delta[3])
5. Clamp any negative values to zero.

## Cautions
- No explicit delta rules exist for V3-EQUAL in retrieved data. This assumption may not align with actual rules.
- Ensure the delta vector is applied to all four tanks simultaneously.
- Verify that clamping to zero is applied after all updates.

Current observations and environment feedback always override this skill.