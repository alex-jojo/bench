# Valve Delta Application for Tank Levels

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict the water levels in four tanks after opening a specified valve with a given comparison case between connected tanks.

## Possible Strategies
1. Identify the specified valve (V2 in this case) and its connected tanks (B and C)
2. Determine the comparison case (LOW, as given) between B and C
3. Retrieve the predefined delta vector for V2's LOW case
4. Apply the delta vector to all four tanks simultaneously
5. Clamp any negative values to zero

## Retrieved Lessons
- For V2 (B-C) with LOW comparison (B < C), the delta vector is [-1, +1, -1, 0] (from state-prediction-tk07-h04)
- Delta vectors are applied simultaneously to all four tanks in [A, B, C, D] order
- Negative values must be clamped to zero

## Execution Checklist
1. Confirm valve identity: V2 (B-C)
2. Verify comparison case: B=3 < C=6 → LOW
3. Retrieve delta vector: [-1, +1, -1, 0]
4. Apply delta to all tanks:
   - A: 4 + (-1) = 3
   - B: 3 + 1 = 4
   - C: 6 + (-1) = 5
   - D: 4 + 0 = 4
5. Clamp values: All values are non-negative

## Cautions
- Ensure correct tank pairs for comparison (V2 = B-C)
- Verify delta vector applies to all four tanks simultaneously
- Clamp results to non-negative values
- This solution assumes the delta vector from state-prediction-tk07-h04 is valid for the given comparison case

Current observations and environment feedback always override this skill.