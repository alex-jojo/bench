# Valve State Prediction Skill

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict the resulting levels of all four tanks after opening a specified valve, based on the comparison case between its connected tanks and the fixed delta vector for that valve and comparison case.

## Possible Strategies
1. Identify the target valve (V1, V2, or V3)
2. Determine the comparison case between the valve's connected tanks
3. Retrieve the delta vector for the specified valve and comparison case
4. Apply the delta vector to all four tanks simultaneously
5. Clamp any negative values to zero

## Retrieved Lessons
- **Valve Delta Rules**: For V1 (A and B), the delta vector for EQUAL comparison is [0, +1, 0, 0] (from state-prediction-tk01-h02). This means B increases by 1 while other tanks remain unchanged.
- **Delta Application**: All four tanks are updated simultaneously using the delta vector, even if the valve only connects to two tanks.
- **Clamping**: Any resulting level below zero is set to zero.

## Execution Checklist
1. **Identify Valve**: Confirm the action is V1.
2. **Determine Comparison Case**: For V1 (A and B), compare A and B. Since A = B (6 = 6), the comparison case is EQUAL.
3. **Retrieve Delta Vector**: Use the delta vector [0, +1, 0, 0] for V1's EQUAL case.
4. **Apply Delta Vector**: 
   - A: 6 + 0 = 6
   - B: 6 + 1 = 7
   - C: 4 + 0 = 4
   - D: 7 + 0 = 7
5. **Clamp Values**: All values are non-negative, so no clamping is needed.

## Cautions
- Ensure the delta vector is correctly applied to all four tanks, even if the valve only connects to two.
- Verify that the comparison case is correctly determined based on the initial state.
- Be aware that some delta vectors may have untested cases for certain comparison types.

Current observations and environment feedback always override this skill.