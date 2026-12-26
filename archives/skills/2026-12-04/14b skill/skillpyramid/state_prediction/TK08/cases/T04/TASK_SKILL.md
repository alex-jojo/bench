# Valve Effect Prediction for TK08

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict water levels [A, B, C, D] after opening a valve (V1/V2/V3) based on pre-defined comparison state rules

## Possible Strategies
1. Identify valve's connected tank pair (V1=A-B, V2=B-C, V3=C-D)
2. Use valve-comparison-logic to determine comparison state (HIGH/LOW/EQUAL)
3. Apply valve-specific change rules based on comparison state
4. Clamp negative values to zero

## Retrieved Lessons
- valve-comparison-logic: Determines comparison state (HIGH/LOW/EQUAL) for connected tanks before valve action
- state-prediction-tk08-h01: For V3 LOW, decreases A and C by 1, increases D by 1
- state-prediction-tk08-h03: Confirms V3 LOW rule: A-1, C-1, D+1

## Execution Checklist
1. Identify valve V3 connects tanks C (LEFT) and D (RIGHT)
2. Confirm comparison state is LOW (C < D)
3. Apply V3 LOW rule:
   - A = A - 1
   - C = C - 1
   - D = D + 1
   - B remains unchanged
4. Clamp any negative values to 0
5. Return final levels [A, B, C, D]

## Cautions
- Only applies to observed comparison states in retrieved skills
- Untested scenarios (e.g., V3 HIGH) require additional validation
- Changes must be applied atomically to all affected tanks

Current observations and environment feedback always override this skill.