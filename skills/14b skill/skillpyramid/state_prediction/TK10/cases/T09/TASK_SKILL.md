# Valve Action Prediction Framework

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
State prediction for water tank levels after opening a valve based on tank comparison cases (HIGH, EQUAL, LOW)

## Possible Strategies
1. Identify valve and its assigned tank pair (V1: A-B, V2: B-C, V3: C-D)
2. Compare assigned tanks to determine case (HIGH, EQUAL, LOW)
3. Retrieve delta vector from predefined rules for valve-comparison case
4. Apply delta vector to all four tanks simultaneously
5. Clamp negative values to zero

## Retrieved Lessons
- From state-prediction-tk10-h14: V2 (B-C) HIGH case applies delta [1, -1, 0, -1] (A+1, B-1, C unchanged, D-1)
- From state-prediction-tk10-h06: Confirmed V2 HIGH case delta [1, -1, 0, -1]
- From valve-comparison-delta-framework: Changes must be applied atomically to all tanks

## Execution Checklist
1. Confirm valve is V2 (assigned to B and C)
2. Verify comparison case is HIGH (B > C): 7 > 2 ✅
3. Apply delta vector [1, -1, 0, -1] to all tanks:
   - A: 8 + 1 = 9
   - B: 7 - 1 = 6
   - C: 2 + 0 = 2
   - D: 0 - 1 = -1 → clamped to 0
4. Final levels: [9, 6, 2, 0]

## Cautions
- Only applies to tested V2 HIGH case (B > C)
- Unobserved cases (EQUAL, LOW for V2) require different rules
- Delta rules must come from predefined valve-comparison tables
- Negative levels must be clamped to zero

Current observations and environment feedback always override this skill.