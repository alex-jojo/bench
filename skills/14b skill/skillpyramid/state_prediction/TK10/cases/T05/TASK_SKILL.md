# Valve Action State Prediction

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
State prediction for water tank levels after applying a valve action based on tank comparison cases (HIGH, EQUAL, LOW)

## Possible Strategies
1. Identify valve and its assigned tank pair (V1: A-B, V2: B-C, V3: C-D)
2. Compare assigned tanks to determine case (HIGH, EQUAL, LOW)
3. Apply predefined delta vector for (valve, case) combination
4. Clamp negative values to zero

## Retrieved Lessons
- From **valve-comparison-delta-framework**: Core methodology for applying valve deltas based on comparison cases
- From **state-prediction-tk10-h07**: V1 LOW case applies [0, -1, 0, +1] delta (B-1, D+1)
- From **state-prediction-tk10-h14**: Confirms V1 LOW case delta pattern
- From **state-prediction-tk10-h06**: Additional validation of V1 LOW case behavior

## Execution Checklist
1. Confirm valve is V1 and comparison case is LOW (A < B)
2. Apply delta vector [0, -1, 0, +1] to all tanks:
   - A: 1 + 0 = 1
   - B: 8 + (-1) = 7
   - C: 8 + 0 = 8
   - D: 9 + 1 = 10
3. Clamp any negative values to 0 (not needed here)
4. Verify all values are non-negative integers

## Cautions
- Only applies to V1 in LOW (A < B) case
- Assumes no concurrent valve operations
- Requires accurate comparison state detection
- Does not handle untested cases (EQUAL/HIGH for V1)

Current observations and environment feedback always override this skill.