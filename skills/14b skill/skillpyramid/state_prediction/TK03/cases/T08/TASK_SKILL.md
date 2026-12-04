# Valve-Driven Water Level Adjustment for V1 (EQUAL)

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict the resulting water levels in tanks A, B, C, D after opening valve V1 when the comparison between its assigned tanks (A and B) is EQUAL.

## Possible Strategies
1. Identify V1's assigned tanks (A and B)
2. Confirm the comparison state is EQUAL (A = B)
3. Apply the predefined delta pattern for V1-EQUAL
4. Clamp any negative values to zero

## Retrieved Lessons
- From `valve-comparison-adjustment-pattern`: The process requires identifying the valve's tanks, determining the comparison state, and applying the corresponding delta.
- From `state-prediction-tk03-h18`: When V1 is EQUAL, the delta is [+1, -1, -1, 0] applied to tanks A, B, C, D respectively.
- From `state-prediction-tk03-h01`: Confirms that V1's behavior depends on the comparison state between its assigned tanks.

## Execution Checklist
1. Verify the valve is V1 and the comparison is EQUAL
2. Apply the delta pattern: A+1, B-1, C-1, D+0
3. Calculate new levels:
   - A: 1 + 1 = 2
   - B: 1 - 1 = 0
   - C: 5 - 1 = 4
   - D: 9 + 0 = 9
4. Clamp any negative values to zero (not needed here)
5. Confirm the final levels [2, 0, 4, 9]

## Cautions
- Delta patterns are task-specific and must be inferred from context
- Cannot assume specific numerical changes without explicit rules
- Ensure the comparison state is correctly identified before applying deltas

Current observations and environment feedback always override this skill.