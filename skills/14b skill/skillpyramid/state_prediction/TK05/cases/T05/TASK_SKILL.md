# Valve Action State Prediction

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict the resulting water levels of four tanks after opening a specified valve, using predefined delta vectors based on pairwise comparisons between assigned tanks.

## Possible Strategies
1. Identify the specified valve and its assigned tank pair (V1: A-B, V2: B-C, V3: C-D)
2. Compare the assigned tanks to determine the relationship (HIGH, EQUAL, LOW)
3. Retrieve the delta vector for the valve-comparison-case pair from observed rules
4. Apply the delta vector to all four tanks simultaneously
5. Clamp negative values to zero

## Retrieved Lessons
- From **state-prediction-tk05-h17**: When V2 is opened and B is LOW relative to C, the delta vector is [A+1, B+0, C+1, D+0]
- From **state-prediction-tk05-h20**: Confirms V2's LOW case results in [A+1, B, C+1, D]
- From **valve-action-rules-based-on-comparisons**: General framework for applying delta vectors based on valve-comparison-case pairs

## Execution Checklist
1. **Identify valve**: V2 (assigned to B and C)
2. **Compare B and C**: B=7, C=10 → LOW (B < C)
3. **Retrieve delta vector**: [A+1, B+0, C+1, D+0] (from observed rules for V2-LOW)
4. **Apply delta to all tanks**:
   - A: 3 + 1 = 4
   - B: 7 + 0 = 7
   - C: 10 + 1 = 11
   - D: 2 + 0 = 2
5. **Clamp negatives**: All values are non-negative

## Cautions
- Only applies to observed comparison cases (V2-LOW in this case)
- Assumes no dynamic rule changes during execution
- Unobserved cases (e.g., V2-HIGH) cannot be generalized from this trajectory

Current observations and environment feedback always override this skill.