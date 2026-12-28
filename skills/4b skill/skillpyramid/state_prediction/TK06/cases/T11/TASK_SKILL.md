# Valve Delta Prediction (TK06 H01)

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict tank levels after opening a valve based on tank comparisons and fixed delta rules.

## Possible Strategies
1. Identify the specified valve (V1: A/B, V2: B/C, V3: C/D)
2. Compare assigned tanks to determine comparison case (LOW, EQUAL, HIGH)
3. Retrieve delta vector for valve and comparison case from established rules
4. Apply delta to all tanks simultaneously with zero clamping

## Retrieved Lessons
- Use delta vectors from valve-delta-rule-inference for comparison cases
- V3 HIGH case uses delta [0, 0, -1, +1] (C > D)
- Zero clamping applies to all tank updates
- Comparison cases must be evaluated in the order of assigned tanks

## Execution Checklist
1. Identify valve as V3 (assigned to C and D)
2. Compare C (8) and D (4): C > D → HIGH case
3. Apply V3 HIGH delta [0, 0, -1, +1]
4. Calculate new levels:
   - A: 5 + 0 = 5 → 5
   - B: 1 + 0 = 1 → 1
   - C: 8 + (-1) = 7 → 7
   - D: 4 + 1 = 5 → 5
5. Verify zero clamping (all values ≥ 0)

## Cautions
- Ensure delta vectors are correctly mapped to valve and comparison case
- Verify zero clamping after updates
- This skill uses observed patterns from state-prediction-tk06-h15
- Current observations override any pre-defined rules