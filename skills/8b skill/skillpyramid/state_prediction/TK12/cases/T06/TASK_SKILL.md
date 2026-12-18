# Predict Water Levels After Valve Action

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict the water levels in four tanks after opening a specified valve (V1, V2, or V3) based on comparison cases between connected tanks.

## Possible Strategies
1. Identify the target valve (V2) and its connected tanks (B and C)
2. Confirm the comparison case (EQUAL) between B and C from initial levels [2,1,1,1]
3. Retrieve delta vector for V2 with EQUAL comparison case: [0, 0, 0, 0]
4. Apply delta to all four tanks simultaneously
5. Clamp negative values to zero

## Retrieved Lessons
- For V2 (B-C) with EQUAL comparison case, the delta vector is [0, 0, 0, 0] (observed in H01, H04)
- All four tanks must be updated simultaneously with the same delta vector
- Negative values must be clamped to zero

## Execution Checklist
- Verify the comparison case between B and C is EQUAL (1 vs 1)
- Confirm delta vector for V2 with EQUAL case is [0, 0, 0, 0]
- Apply delta to all four tanks: A=2+0=2, B=1+0=1, C=1+0=1, D=1+0=1
- Ensure no negative values require clamping

## Cautions
- The delta vector applies to all four tanks regardless of valve connection
- Ensure the comparison case matches the initial state exactly
- No trajectory anomalies observed for this specific case

Current observations and environment feedback always override this skill.