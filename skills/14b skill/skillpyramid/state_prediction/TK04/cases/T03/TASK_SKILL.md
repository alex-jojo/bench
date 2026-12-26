# Valve Action Prediction for Tank System TK04

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
State prediction for four-tank water system after opening a single valve (V1, V2, or V3) based on tank comparison cases (HIGH, EQUAL, LOW).

## Possible Strategies
1. Identify valve assignment (V1: A-B, V2: B-C, V3: C-D)
2. Determine comparison case from initial state (HIGH, EQUAL, LOW)
3. Apply predefined delta vector for valve/comparison case
4. Clamp negative values to zero

## Retrieved Lessons
- Valve delta rules require knowing the comparison case before opening (valve-action-delta-rules-abstraction)
- For V3 in HIGH (C > D) case, delta vector is [0, -1, 0, +1] (state-prediction-tk04-h06, state-prediction-tk04-h07)
- Changes apply to all tanks simultaneously with zero-clamping (state-prediction-tk04-h20)

## Execution Checklist
1. Confirm valve is V3 (assigned to C-D)
2. Verify initial state [2, 3, 6, 3] shows C=6 > D=3 (HIGH comparison)
3. Apply delta vector [0, -1, 0, +1] to all tanks:
   - A: 2 + 0 = 2
   - B: 3 + (-1) = 2
   - C: 6 + 0 = 6
   - D: 3 + 1 = 4
4. Clamp any negative values to 0 (not needed here)
5. Output final state [2, 2, 6, 4]

## Cautions
- Only applies to single valve operations (no concurrent valve actions)
- Delta vectors are specific to comparison cases (HIGH, EQUAL, LOW)
- Negative tank levels are clamped to zero
- No rules exist for unobserved cases (e.g., V3 EQUAL or LOW)

Current observations and environment feedback always override this skill.