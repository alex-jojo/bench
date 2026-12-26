# Valve Effect Prediction for Tank System TK04

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict the resulting water levels in all four tanks after opening a specified valve, using comparison states (HIGH/LOW/EQUAL) and trajectory-specific rules.

## Possible Strategies
1. Identify the valve's connected tank pair (V2 connects B and C)
2. Compare the levels of connected tanks to determine the comparison state
3. Apply the fixed delta pattern for the valve and comparison state
4. Clamp any negative levels to zero

## Retrieved Lessons
- The tank-comparison-based-valve-effect skill provides the core logic for determining the comparison state (HIGH/LOW/EQUAL) between connected tanks.
- The state-prediction-tk04-h18 skill defines specific rules for V2 when the comparison is HIGH: +1 A, -1 B, +1 C.
- The state-prediction-tk04-h04 skill emphasizes applying fixed delta patterns simultaneously to all affected tanks and clamping negative levels to zero.

## Execution Checklist
1. Confirm the valve is V2 and the comparison state is HIGH
2. Apply the rule: 
   - A = A + 1
   - B = B - 1
   - C = C + 1
   - D remains unchanged
3. Clamp any negative values to zero
4. Verify the final levels match the expected pattern from H18 trajectory

## Cautions
- Only the specified valve (V2) is active; other valves remain closed
- Changes must be applied to all affected tanks simultaneously
- Negative levels must be clamped to zero
- This skill assumes the provided comparison state (HIGH) is accurate

Current observations and environment feedback always override this skill.