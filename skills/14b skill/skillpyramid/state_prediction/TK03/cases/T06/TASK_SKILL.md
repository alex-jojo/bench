# Valve Action State Prediction

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict water levels in tanks A-D after opening a specified valve (V1, V2, V3) based on initial levels and pairwise comparison state (HIGH, EQUAL, LOW).

## Possible Strategies
1. Identify valve and connected tanks (V2 connects B and C)
2. Compare connected tanks to determine case (B=4 < C=8 → LOW)
3. Apply predefined delta vector for V2 LOW case (A-1, B-1, C+1, D-0)
4. Clamp negative values to zero

## Retrieved Lessons
- From state-prediction-tk03-h05: V2 LOW case applies delta [-1, -1, +1, 0] (A-1, B-1, C+1, D-0)
- From valve-action-state-prediction: Delta vectors must be applied simultaneously to all tanks
- From state-prediction-tk03-h02: V2 LOW case involves B decreasing and C increasing

## Execution Checklist
1. Confirm valve is V2 (connects B and C)
2. Verify comparison state is LOW (B=4 < C=8)
3. Apply delta vector [-1, -1, +1, 0] to all tanks:
   - A: 2 - 1 = 1
   - B: 4 - 1 = 3
   - C: 8 + 1 = 9
   - D: 3 + 0 = 3
4. Clamp any negative values to zero (not needed here)
5. Return final state [1, 3, 9, 3]

## Cautions
- Only one valve opens at a time (V2 in this case)
- Delta vectors must be applied simultaneously
- Negative levels are clamped to zero
- Rules are specific to valve-comparison pairs

Current observations and environment feedback always override this skill.