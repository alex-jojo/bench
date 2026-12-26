# Valve Action State Prediction

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict the resulting water levels in four tanks after opening a specified valve, based on comparison cases and fixed change vectors.

## Possible Strategies
1. Identify the specified valve (V1, V2, or V3)
2. Compare the assigned tanks to determine the comparison case (HIGH, EQUAL, LOW)
3. Apply the pre-defined delta vector for the valve and comparison case
4. Clamp any negative values to zero

## Retrieved Lessons
- From state-prediction-tk08-h15: V1 (A-B) in HIGH case uses delta [0, +1, 0, 0] (B increases by 1)
- From state-prediction-tk08-h09: Confirms V1 HIGH case behavior with B increasing by 1
- From state-prediction-tk08-h01: Additional validation of V1 HIGH case delta [0, +1, 0, 0]

## Execution Checklist
1. Identify valve V1 (affects A and B)
2. Compare A and B levels:
   - A=4, B=2 → A > B → HIGH case
3. Apply delta vector [0, +1, 0, 0]:
   - A: 4 + 0 = 4
   - B: 2 + 1 = 3
   - C: 4 + 0 = 4
   - D: 2 + 0 = 2
4. Clamp values (all non-negative in this case)

## Cautions
- Only applies to V1 action with HIGH comparison case (A > B)
- Assumes no external interference during valve operation
- Does not account for unobserved comparison cases (EQUAL, LOW for V1)
- Negative levels are clamped to zero as per rules

Current observations and environment feedback always override this skill.