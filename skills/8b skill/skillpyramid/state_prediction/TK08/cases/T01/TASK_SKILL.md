# Predict Tank Levels After Valve Operation

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict water levels in four tanks after opening a specified valve (V1/V2/V3) with a known comparison case (LOW/EQUAL/HIGH) between its connected tanks.

## Possible Strategies
1. Identify the target valve (V3) and comparison case (LOW)
2. Retrieve the delta vector for V3 LOW from the valve-delta-vectors-for-comparison-cases skill
3. Apply the delta vector to all four tanks simultaneously
4. Clamp any negative values to zero

## Retrieved Lessons
- The delta vector for V3 LOW is [-1, 0, -1, +1] (from valve-delta-vectors-for-comparison-cases)
- All four tanks receive delta updates even if not directly connected to the valve
- Negative values must be clamped to zero

## Execution Checklist
1. Confirm valve is V3 and comparison case is LOW
2. Apply delta vector [-1, 0, -1, +1] to all tanks:
   - A: 6 + (-1) = 5
   - B: 7 + 0 = 7
   - C: 6 + (-1) = 5
   - D: 7 + 1 = 8
3. Verify all values are ≥0 (no clamping needed in this case)

## Cautions
- This calculation assumes the delta vector for V3 LOW is [-1, 0, -1, +1]
- The delta vector affects all four tanks even if not directly connected to V3
- No examples exist for V3 EQUAL/HIGH cases

Current observations and environment feedback always override this skill.