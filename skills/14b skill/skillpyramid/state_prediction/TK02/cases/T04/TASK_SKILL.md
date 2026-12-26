# Valve State Prediction Based on Delta Rules

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict water levels after opening a specified valve (V1, V2, or V3) based on predefined delta vectors for comparison cases (HIGH, EQUAL, LOW) between connected tanks, clamping negative values to zero.

## Possible Strategies
Apply valve-specific delta vectors based on comparison states between connected tanks, using predefined rules from tested trajectories. For V3, compare C and D levels to determine the comparison case and apply the corresponding delta vector.

## Retrieved Lessons
- **valve-delta-application**: Core logic for applying delta vectors and clamping negative values to zero.
- **state-prediction-tk02-h10**: Defines delta vector for V3 HIGH case as [-1, 0, -1, 0].
- **state-prediction-tk02-h01**: Provides additional context for V3 delta rules when C > D.

## Execution Checklist
1. **Identify the specified valve** (V3 in this case).
2. **Compare connected tanks** (C and D for V3).
   - Current levels: C = 10, D = 2 → Comparison case is HIGH (C > D).
3. **Retrieve the delta vector** for V3 HIGH from predefined rules: [-1, 0, -1, 0].
4. **Apply the delta vector** to all four tanks simultaneously:
   - A: 1 + (-1) = 0
   - B: 9 + 0 = 9
   - C: 10 + (-1) = 9
   - D: 2 + 0 = 2
5. **Clamp any negative values** to zero (A becomes 0, which is already valid).

## Cautions
- Ensure the correct delta vector is used for the valve and comparison case. Discrepancies between skills may require prioritizing the most directly referenced rule (e.g., from state-prediction-tk02-h10).
- Only one valve can be active at a time; other valves remain inactive.
- Negative tank levels are not allowed and must be clamped to zero.

Current observations and environment feedback always override this skill.