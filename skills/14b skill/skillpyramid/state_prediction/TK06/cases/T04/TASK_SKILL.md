# Valve Action Prediction Based on Comparison

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict the four-tank water levels after opening a specific valve (V1, V2, or V3) based on the initial levels and the comparison case between the valve's assigned tanks.

## Possible Strategies
1. Identify the valve and its assigned tanks (V1: A-B, V2: B-C, V3: C-D)
2. Determine the comparison case (HIGH, LOW, EQUAL) between the assigned tanks
3. Apply the predefined delta vector for the valve and comparison case
4. Clamp all tank levels to ≥0 after applying the delta

## Retrieved Lessons
- From **valve-action-rules-based-on-tank-comparison-cases**: Delta vectors are valve-specific and depend on the comparison case (HIGH, LOW, EQUAL). Changes to all four tanks are applied simultaneously.
- From **state-prediction-tk06-h15**: V1's LOW case delta is `[-1, 0, 0, 0]` (A decreases by 1, others unchanged).
- From **state-prediction-tk06-h08**: V1's HIGH case delta is `[+1, 0, -1, +1]` (A increases by 1, C decreases by 1, D increases by 1).

## Execution Checklist
1. Confirm the valve is V1 (assigned to A and B)
2. Verify the comparison case is LOW (A < B)
3. Apply delta vector `[-1, 0, 0, 0]` to all four tanks:
   - A = max(0, 6 + (-1)) = 5
   - B = max(0, 7 + 0) = 7
   - C = max(0, 3 + 0) = 3
   - D = max(0, 1 + 0) = 1
4. Ensure no tank level falls below zero

## Cautions
- Requires access to valve-specific delta rules for each comparison case
- Assumes no concurrent valve operations
- Must handle negative clamping explicitly
- If delta rules are not explicitly defined, use observed patterns from similar cases (e.g., V1 LOW case delta from state-prediction-tk06-h15)

Current observations and environment feedback always override this skill.