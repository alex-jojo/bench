# Predict Tank Levels After Valve Operation

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict the water levels in four tanks after opening a specified valve with a given comparison case between its connected tanks.

## Possible Strategies
1. Identify the target valve (V2) and the comparison case (EQUAL) between its connected tanks (B and C).
2. Retrieve the delta vector for the valve and comparison case from the rule table.
3. Apply the delta vector to all four tanks simultaneously, ensuring non-negative values.

## Retrieved Lessons
- **Valve Delta Vectors for Comparison Cases**: Use the rule table to determine the delta vector for V2 with EQUAL comparison. The delta vector is [-1, -1, 0, 0].
- **Clamping Behavior**: Ensure all resulting levels are non-negative by applying `max(0, before[i] + delta[i])`.

## Execution Checklist
1. **Identify Valve and Comparison Case**: Confirm the action is V2 and the comparison case is EQUAL.
2. **Retrieve Delta Vector**: Use the rule table for V2 EQUAL: Δ = [-1, -1, 0, 0].
3. **Apply Delta Vector**:
   - A: 6 + (-1) = 5
   - B: 4 + (-1) = 3
   - C: 4 + 0 = 4
   - D: 6 + 0 = 6
4. **Clamp Values**: All values are non-negative, so no clamping is needed.

## Cautions
- Ensure the delta vector is correctly applied to all four tanks, even those not directly connected to the valve.
- Verify that the comparison case matches the initial state before applying the delta vector.
Current observations and environment feedback always override this skill.