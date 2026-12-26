# Valve Action State Prediction

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict the final water levels in tanks [A, B, C, D] after opening a specified valve, using predefined delta vectors based on tank comparisons.

## Possible Strategies
1. Identify the valve and its connected tanks (V1: A-B, V2: B-C, V3: C-D)
2. Compare the connected tanks to determine the comparison case (HIGH, EQUAL, LOW)
3. Apply the corresponding delta vector from rule tables for that valve/comparison case
4. Update all four tanks simultaneously, clamping negative values to zero

## Retrieved Lessons
- From **valve-action-rule-application**: Delta vectors must be applied to all four tanks simultaneously, with non-negative clamping
- From **valve-action-comparison-based-prediction**: Comparison cases are determined by the relative levels of connected tanks
- From **state-prediction-tk12-h16**: V1-HIGH applies delta [-1, 0, +1, -1] to tanks [A, B, C, D]

## Execution Checklist
1. Confirm valve is V1 (connected to A and B)
2. Verify comparison case is HIGH (A > B)
3. Apply delta vector [-1, 0, +1, -1] to all tanks:
   - A: 3 + (-1) = 2
   - B: 1 + 0 = 1
   - C: 7 + 1 = 8
   - D: 0 + (-1) = 0 (clamped)
4. Validate final levels [2, 1, 8, 0] match expected changes for V1-HIGH

## Cautions
- Only applies to V1-HIGH case; other valves/comparison cases require different delta vectors
- Always clamp tank levels to zero if negative
- Requires explicit rule tables for other valve/comparison combinations

Current observations and environment feedback always override this skill.