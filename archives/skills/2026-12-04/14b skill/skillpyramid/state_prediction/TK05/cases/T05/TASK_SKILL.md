# Valve Action Effects Based on Tank Comparisons

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict water levels in four tanks after opening a valve (V1, V2, or V3) based on the comparison state (HIGH, EQUAL, LOW) between the valve's assigned tanks.

## Possible Strategies
1. Identify the valve's assigned tanks:
   - V1: A-B
   - V2: B-C
   - V3: C-D
2. Compare the left and right tanks of the valve:
   - HIGH: left > right
   - EQUAL: left == right
   - LOW: left < right
3. Apply the valve-specific changes for the observed comparison state:
   - For V2 (B-C) with LOW (B < C): A+1, C+1 (from state-prediction-tk05-h06)
4. Clamp all levels to zero if negative.

## Retrieved Lessons
- From state-prediction-tk05-h06: V2 LOW (B < C) causes A+1 and C+1.
- From state-prediction-tk05-h02: V2 LOW (B < C) causes A+1 and C+1 (consistent with h06).
- From state-prediction-tk05-h09: V2 LOW (B < C) causes A+1 and C+1 (confirmed across multiple trajectories).

## Execution Checklist
1. Confirm the valve being opened (V2 in this case).
2. Identify the comparison state (LOW for B < C).
3. Apply the delta for V2 LOW:
   - A = 3 → 3 + 1 = 4
   - C = 10 → 10 + 1 = 11
   - B and D remain unchanged (7 and 2).
4. Clamp any negative values to zero (not needed here).
5. Final levels: [4, 7, 11, 2].

## Cautions
- Delta patterns are fixed per valve/comparison pair but must be inferred from examples.
- Only the specified valve (V2) is active; other valves remain closed.
- Negative clamping is required after all adjustments.

Current observations and environment feedback always override this skill.