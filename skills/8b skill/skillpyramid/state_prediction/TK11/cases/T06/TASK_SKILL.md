# Valve Operation Prediction

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predicts water levels in four tanks after opening a specified valve (V1/V2/V3) based on comparison cases between connected tanks.

## Possible Strategies
1. Identify the specified valve (V3) and comparison case (LOW)
2. Retrieve the delta vector from valve-delta-rules for V3 and LOW case
3. Apply the delta vector to all four tanks simultaneously
4. Clamp any negative values to zero

## Retrieved Lessons
- Valve V3 has a fixed delta vector for LOW comparison case: [0, +1, 0, 0]
- All four tanks must be updated with the delta vector simultaneously
- Negative values must be clamped to zero

## Execution Checklist
- Confirm valve is V3
- Verify comparison case is LOW (C < D)
- Apply delta vector [0, +1, 0, 0] to all tanks
- Ensure no tank level falls below zero

## Cautions
- Only V3 is active; other valves remain unchanged
- Deltas are fixed per valve/comparison case
- Clamping to zero is enforced for negative values

Current observations and environment feedback always override this skill.