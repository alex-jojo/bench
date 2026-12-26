# Valve Action State Prediction

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict the final water levels in tanks A, B, C, D after opening a specified valve (V1/V2/V3) based on comparison cases (HIGH/EQUAL/LOW) and predefined delta vectors.

## Possible Strategies
1. Identify valve assignment (V1: A-B, V2: B-C, V3: C-D)
2. Compare assigned tanks to determine comparison case (HIGH, EQUAL, LOW)
3. Retrieve delta vector for valve-comparison pair from rule table
4. Apply delta to all tanks simultaneously with zero-clamping

## Retrieved Lessons
- **valve-action-rules-based-on-comparisons**: Confirms the general workflow of using conditional delta vectors based on pairwise comparisons.
- **state-prediction-tk05-h17**: Demonstrates how to handle V2 in LOW comparison case with delta [1,0,1,0].
- **state-prediction-tk05-h01**: Provides evidence for V2 in HIGH comparison case with delta [0,0,1,0].

## Execution Checklist
1. Confirm valve assignment (V2: B-C comparison)
2. Compare B (9) and C (2) → HIGH (B > C)
3. Retrieve delta for V2-HIGH case: [0, 0, 1, 0]
4. Apply delta to before state [5,9,2,9]:
   - A: 5 + 0 = 5
   - B: 9 + 0 = 9
   - C: 2 + 1 = 3
   - D: 9 + 0 = 9
5. Clamp negative values (none needed here)

## Cautions
- Delta rules are valve-comparison specific; assume no evidence for unobserved cases
- Only one valve opens at a time
- Negative levels are clamped to zero
- Comparison case must be accurately determined from before state

Current observations and environment feedback always override this skill.