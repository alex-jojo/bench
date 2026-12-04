# Valve Effect Prediction for TK04

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict the final water levels [A, B, C, D] after opening a specified valve (V1, V2, or V3) based on tank comparison states (HIGH/LOW/EQUAL) and trajectory-specific rules.

## Possible Strategies
1. Identify the valve's connected tank pair (V1: A-B, V2: B-C, V3: C-D)
2. Compare the levels of the connected tanks to determine the state (HIGH/LOW/EQUAL)
3. Apply the pre-defined change pattern for the valve and state
4. Clamp any negative levels to zero

## Retrieved Lessons
- **tank-comparison-based-valve-effect**: Provides core logic for determining comparison states (HIGH/LOW/EQUAL) for valve-connected tanks.
- **state-prediction-tk04-h18**: Confirms that for V3 EQUAL, D increases by +1 while other tanks remain unchanged.
- **state-prediction-tk04-h10**: Validates that V3 EQUAL consistently increases D by +1 in observed cases.

## Execution Checklist
1. Confirm the valve action is V3
2. Identify connected tanks C and D
3. Verify the comparison state is EQUAL (C = D)
4. Apply the rule: For V3 EQUAL, increase D by +1
5. Leave other tanks (A, B, C) unchanged
6. Clamp any negative levels to zero (not needed in this case)
7. Return final levels [A, B, C, D]

## Cautions
- Only the specified valve (V3) is active; other valves remain closed.
- Changes are applied to all four tanks simultaneously based on valve-specific rules.
- Negative levels must be clamped to zero, even if not explicitly mentioned in the rule.
- Rules are derived from observed trajectories (e.g., H18, H10) and may not cover all edge cases.

Current observations and environment feedback always override this skill.