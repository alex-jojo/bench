# Valve Action Prediction for TK05

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict the four-tank water levels after opening a specified valve (V1, V2, or V3) using comparison-case-specific delta vectors.

## Possible Strategies
1. Identify the valve and its assigned tank pair (V1: A-B, V2: B-C, V3: C-D)
2. Compare the assigned tanks to determine the relationship (HIGH, EQUAL, LOW)
3. Retrieve the delta vector for the valve-comparison case pair
4. Apply the delta vector to all four tanks simultaneously
5. Clamp negative values to zero

## Retrieved Lessons
- From **valve-action-rules-based-on-comparisons**: Delta vectors depend on valve and comparison case, with changes applied to all four tanks simultaneously.
- From **state-prediction-tk05-h20**: Confirmed V3 HIGH case applies delta [0, -1, 0, -1] to tanks [A, B, C, D].
- From **state-prediction-tk05-h02**: V3 HIGH case consistently reduces B and D by 1 while keeping A and C unchanged.

## Execution Checklist
1. **Identify valve**: V3 (assigned to C-D)
2. **Compare C and D**: C=7, D=4 → HIGH (left > right)
3. **Retrieve delta**: For V3 HIGH, delta is [0, -1, 0, -1]
4. **Apply delta**:
   - A: 2 + 0 = 2
   - B: 4 + (-1) = 3
   - C: 7 + 0 = 7
   - D: 4 + (-1) = 3
5. **Clamp negatives**: All values ≥ 0

## Cautions
- Requires accurate identification of comparison cases from initial state
- Delta vectors are valve/comparison-case specific; assume no unobserved rules
- Only one valve opens at a time; other valves remain inactive

Current observations and environment feedback always override this skill.