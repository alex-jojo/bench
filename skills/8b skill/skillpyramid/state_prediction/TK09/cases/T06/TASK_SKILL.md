# Valve Effect Prediction Skill

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predicts the water levels in all four tanks after opening a specified valve with a known comparison case between its connected tanks.

## Possible Strategies
1. Identify the valve (V2) and its connected tanks (B and C)
2. Confirm the comparison case (LOW) between B and C levels
3. Apply the fixed delta vector for V2 when comparison is LOW
4. Update all four tanks simultaneously using the delta vector
5. Clamp any negative values to zero

## Retrieved Lessons
- Valve V2 (B-C) with LOW comparison case uses delta vector [0, -1, +1, 0] (from state-prediction-tk09-h09)
- All tanks must be updated simultaneously with the same delta vector
- Negative values must be clamped to zero

## Execution Checklist
1. Verify valve is V2 (connected to B and C)
2. Confirm B=2 < C=4 (LOW comparison)
3. Apply delta vector [0, -1, +1, 0] to all tanks:
   - A: 5 + 0 = 5
   - B: 2 - 1 = 1
   - C: 4 + 1 = 5
   - D: 5 + 0 = 5
4. Ensure all values are ≥0 (already satisfied)
5. Return final levels [5, 1, 5, 5]

## Cautions
- Ensure delta vector applies to all four tanks, not just connected ones
- Clamp results to minimum 0 even if not explicitly mentioned in rules
- Verify comparison case matches the valve's connected tanks

Current observations and environment feedback always override this skill.