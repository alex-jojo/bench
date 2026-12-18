# Predict Water Levels After Valve Opening

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict the water levels of four tanks after opening a specified valve, using comparison cases and fixed delta rules.

## Possible Strategies
1. Identify the valve (V1, V2, or V3) and its connected tanks.
2. Compare the levels of the connected tanks to determine the comparison case (HIGH, EQUAL, LOW).
3. Retrieve the delta vector for the specified valve and comparison case from predefined rules.
4. Apply the delta vector to all four tanks simultaneously, clamping negative values to zero.
5. Return the updated levels in [A, B, C, D] order.

## Retrieved Lessons
- **Valve Delta Rules**: For V1 (A-B), EQUAL comparison uses delta [0, 0, 0, 0] (from state-prediction-tk09-h09). 
- **Clamping Rule**: Ensure all tank levels are ≥0 after applying deltas.
- **Simultaneous Updates**: Apply deltas to all tanks at once, even if the valve connects only two.

## Execution Checklist
1. **Confirm Valve**: Identify the specified valve (V1 in this case).
2. **Determine Comparison Case**: Compare A and B. Since both are 7, the case is EQUAL.
3. **Fetch Delta Vector**: Use [0, 0, 0, 0] for V1/EQUAL (from state-prediction-tk09-h09).
4. **Apply Deltas**: 
   - A: 7 + 0 = 7
   - B: 7 + 0 = 7
   - C: 4 + 0 = 4
   - D: 8 + 0 = 8
5. **Clamp Values**: All values are already ≥0.

## Cautions
- Ensure the delta vector matches the valve-comparison pair.
- Apply deltas simultaneously to all tanks.
- Clamp negative values to zero even if not explicitly mentioned.
Current observations and environment feedback always override this skill.