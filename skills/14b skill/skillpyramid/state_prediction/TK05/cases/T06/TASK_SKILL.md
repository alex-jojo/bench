# Valve Action State Prediction

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict the final water levels in four tanks after opening a specified valve, using conditional delta vectors based on pairwise comparisons between assigned tanks.

## Possible Strategies
1. Identify the valve and its assigned tank pair (V1: A-B, V2: B-C, V3: C-D)
2. Compare the assigned tanks to determine the comparison case (HIGH, EQUAL, LOW)
3. Retrieve the delta vector for the valve-comparison pair from observed rules
4. Apply the delta vector to all four tanks simultaneously
5. Clamp negative values to zero

## Retrieved Lessons
- **valve-action-rules-based-on-comparisons**: Provides schema for conditional delta vectors based on pairwise comparisons. Rules must be explicitly defined for each valve-comparison case.
- **state-prediction-tk05-h09**: Confirms that for V1 in HIGH (A > B) case, delta vector is [-1, +1, 0, +1]. This was observed in step 3 where [10,8,8,10] → [8,9,9,11].
- **state-prediction-tk05-h17**: Shows that V1 rules are only defined for LOW (A < B) case in some trajectories, but not for HIGH or EQUAL.

## Execution Checklist
1. Confirm the valve is V1 (assigned to A-B)
2. Compare A (5) and B (2) → HIGH (A > B)
3. Retrieve delta vector for V1-HIGH from rules ([-1, +1, 0, +1])
4. Apply delta to all tanks:
   - A: 5 + (-1) = 4
   - B: 2 + 1 = 3
   - C: 3 + 0 = 3
   - D: 6 + 1 = 7
5. Clamp any negative values to zero (none needed here)

## Cautions
- No rule table is provided, so deltas must be inferred from observed trajectories. Only V1-HIGH is supported by h09 evidence.
- Unobserved cases (like V1-EQUAL or V1-LOW) cannot be generalized.
- Always verify that the observed delta matches the comparison case and valve.

Current observations and environment feedback always override this skill.