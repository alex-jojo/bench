# Valve Action State Prediction

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict the four-tank water levels after opening a specified valve (V1, V2, or V3) based on predefined delta rules conditioned on tank comparisons (HIGH, EQUAL, LOW).

## Possible Strategies
1. Identify the valve and its assigned tank pair (V1: A-B, V2: B-C, V3: C-D)
2. Compare the assigned tanks to determine the case (HIGH, EQUAL, or LOW)
3. Retrieve the delta vector for the valve and comparison case from predefined rules
4. Apply the delta vector to all four tanks simultaneously
5. Clamp any negative tank levels to 0

## Retrieved Lessons
- From **valve-comparison-delta-framework**: Delta rules must be explicitly defined for each valve-comparison case. Changes are applied atomically; partial updates are invalid.
- From **state-prediction-tk10-h01**: For V1 (A-B) HIGH, apply delta `[+1, 0, -1, +1]` (e.g., step 4: [6,4,5,6] → [7,4,4,7]).
- From **state-prediction-tk10-h06**: Confirms V1 HIGH delta as `[+1, 0, -1, +1]` (e.g., step 4: [7,7,6,5] → [7,8,5,5]).

## Execution Checklist
1. **Identify valve**: Confirm action is V1 (assigned to A-B).
2. **Determine comparison case**: Compare A (8) and B (6) → HIGH (A > B).
3. **Retrieve delta vector**: Use `[+1, 0, -1, +1]` for V1 HIGH.
4. **Apply delta to all tanks**:
   - A: 8 + 1 = 9
   - B: 6 + 0 = 6
   - C: 8 + (-1) = 7
   - D: 7 + 1 = 8
5. **Clamp negatives**: All values are non-negative, no adjustment needed.

## Cautions
- Requires access to valve-specific rule tables (not explicitly provided in this task).
- Assumes no dynamic environment changes during valve operation.
- Unobserved cases (e.g., V1 EQUAL or LOW) require additional data.
- Delta rules may vary between trajectories; this solution is based on H01/H06 observations.

Current observations and environment feedback always override this skill.