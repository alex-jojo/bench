# Valve Action Prediction

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict the resulting levels of four tanks after activating a specific valve based on comparison cases and predefined delta vectors.

## Possible Strategies
1. Identify the specified valve (V1, V2, or V3)
2. Compare the tanks assigned to the valve
3. Retrieve the delta vector for the valve and comparison case
4. Apply the delta vector to all four tanks
5. Clamp negative values to zero

## Retrieved Lessons
- Valve V2 affects tanks B and C
- Comparison cases: HIGH (left > right), EQUAL (left = right), LOW (left < right)
- Delta vectors are environment-specific and derived from observed transitions
- Apply changes simultaneously to all tanks

## Execution Checklist
1. Confirm valve identifier from action parameter
2. Compare tanks assigned to the valve (V1: A/B, V2: B/C, V3: C/D)
3. Determine comparison case (HIGH, EQUAL, or LOW)
4. Retrieve delta vector from environment rules for (valve, comparison_case)
   - For V2 in EQUAL case: [0, 0, +1, 0] (from state-prediction-tk02-h13)
5. Apply delta vector to all four tanks: [A, B, C, D]
6. Clamp all values to zero if negative

## Cautions
- Delta vectors are environment-specific and must be retrieved from the rules
- Only the specified valve is active; other valves have no effect
- Changes apply simultaneously to all tanks
- Current observations and environment feedback always override this skill