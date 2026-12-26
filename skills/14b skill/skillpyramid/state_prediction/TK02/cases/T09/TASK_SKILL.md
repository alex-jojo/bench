# Valve Action Prediction for Tank Levels

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict the resulting water levels in all four tanks after opening a specified valve, based on predefined delta vectors for each valve-comparison case, with negative values clamped to zero.

## Possible Strategies
Apply the valve-specific delta vector determined by the comparison state of its connected tanks, using the predefined rules from trajectory H10. Clamp any resulting negative values to zero.

## Retrieved Lessons
- **valve-delta-application**: Provides the core logic for applying delta vectors and clamping negative values.
- **state-prediction-tk02-h10**: Defines the delta vector for V3 when the comparison is LOW as [-1, 0, -1, 0].
- **state-prediction-tk02-h01**: Confirms the workflow of identifying the valve, comparing connected tanks, and applying the delta vector.

## Execution Checklist
1. **Identify the specified valve**: V3 (connected to tanks C and D).
2. **Determine comparison case**: Compare C (1) and D (2). Since C < D, the comparison case is LOW.
3. **Retrieve delta vector**: From predefined rules, V3 with LOW comparison uses delta [-1, 0, -1, 0].
4. **Apply delta vector to all tanks**:
   - A: 8 + (-1) = 7
   - B: 6 + 0 = 6
   - C: 1 + (-1) = 0
   - D: 2 + 0 = 2
5. **Clamp negatives to zero**: All values are non-negative, so no changes needed.

## Cautions
- Ensure the delta vector matches the valve and comparison case exactly.
- Always clamp negative values to zero, even if not explicitly mentioned in the rules.
- This solution assumes the delta vector for V3 LOW is [-1, 0, -1, 0], as defined in state-prediction-tk02-h10.

Current observations and environment feedback always override this skill.