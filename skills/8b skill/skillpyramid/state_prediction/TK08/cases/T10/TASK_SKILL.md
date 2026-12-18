# Predict Tank Levels After Valve Operation

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict water levels in four tanks after opening a specified valve (V1/V2/V3) with a known comparison case (LOW/EQUAL/HIGH) between its connected tanks.

## Possible Strategies
1. Identify the valve (V2) and comparison case (HIGH) from the input
2. Retrieve the delta vector for V2 HIGH from the valve-delta-vectors-for-comparison-cases skill
3. Apply the delta vector [-1, +1, -1, 0] to all four tanks simultaneously
4. Clamp any negative values to zero

## Retrieved Lessons
- Valve V2 (B-C) with HIGH comparison case uses delta vector [-1, +1, -1, 0]
- Delta vectors affect all four tanks even if not directly connected to the valve
- Negative values must be clamped to zero

## Execution Checklist
1. Confirm valve is V2 and comparison case is HIGH
2. Apply delta vector [-1, +1, -1, 0] to [A, B, C, D] levels
3. Calculate new levels:
   - A: max(0, 0 + (-1)) = 0
   - B: 6 + 1 = 7
   - C: 1 + (-1) = 0
   - D: 5 + 0 = 5
4. Output final levels [0, 7, 0, 5]

## Cautions
- Only applies to V2 HIGH comparison case
- Delta vectors affect all tanks even if not directly connected
- Clamping ensures no negative values

Current observations and environment feedback always override this skill.