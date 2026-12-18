# Valve Level Prediction

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict water levels in four tanks after opening a specified valve (V1/V2/V3) based on comparison cases between connected tanks.

## Possible Strategies
1. Identify the specified valve (V2 in this case)
2. Compare connected tanks (B and C for V2)
3. Apply pre-defined delta vector for V2 with HIGH comparison case
4. Update all four tanks simultaneously with delta values
5. Clamp negative values to zero

## Retrieved Lessons
- For V2 (B-C) with HIGH comparison case, the delta vector is [1, -1, 0, -1] as per observed trajectories
- All four tanks receive the same delta vector simultaneously
- Negative values must be clamped to zero

## Execution Checklist
- Verify valve is V2
- Confirm B (9) > C (3) for HIGH comparison case
- Apply delta [1, -1, 0, -1] to [8, 9, 3, 4]
- Calculate new levels: 
  A: 8 + 1 = 9
  B: 9 - 1 = 8
  C: 3 + 0 = 3
  D: 4 - 1 = 3
- Ensure all values are non-negative

## Cautions
- Ensure correct tank pairs are compared (B-C for V2)
- All four tanks must receive the same delta vector simultaneously
- Values must be clamped to zero after any adjustment

Current observations and environment feedback always override this skill.