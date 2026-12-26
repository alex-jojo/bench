# Valve Action State Prediction

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict water levels in tanks A, B, C, D after opening a specified valve (V1/V2/V3) based on tank comparison states (HIGH, LOW, EQUAL) and predefined delta vectors.

## Possible Strategies
1. Identify the valve being opened (V1/V2/V3)
2. Compare assigned tanks for the valve:
   - V1: A vs B
   - V2: B vs C
   - V3: C vs D
3. Classify comparison as HIGH, LOW, or EQUAL
4. Apply valve-specific delta vector for that comparison case
5. Clamp negative values to zero

## Retrieved Lessons
- Valve-specific delta vectors depend on comparison case (e.g., V3 in HIGH case increases A and C by 1)
- Delta application affects all four tanks simultaneously
- Negative levels must be clamped to zero
- Trajectory H08 confirms V3 HIGH case increases A and C by 1

## Execution Checklist
1. Confirm valve is V3 and comparison case is HIGH (C > D)
2. Retrieve delta vector for V3 HIGH case: [1, 0, 1, 0]
3. Apply delta to all tanks:
   - A: 5 + 1 = 6
   - B: 7 + 0 = 7
   - C: 6 + 1 = 7
   - D: 2 + 0 = 2
4. Clamp any negative values to zero (not needed here)
5. Verify final state: [6, 7, 7, 2]

## Cautions
- Delta vectors are valve/comparison case specific
- Requires access to predefined rule table for delta vectors
- Must apply all changes simultaneously
- Negative levels must be clamped to zero
- Unobserved comparison cases may require fallback rules

Current observations and environment feedback always override this skill.