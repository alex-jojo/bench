# Valve Action State Prediction

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
State prediction for valve-based water level changes when a single valve is opened, using predefined delta vectors based on pairwise comparisons between assigned tanks.

## Possible Strategies
1. Identify the specified valve (V3) and its assigned tanks (C and D)
2. Determine the comparison case (EQUAL) from the initial state
3. Apply the rule-based delta vector for V3 EQUAL case
4. Clamp any negative values to zero

## Retrieved Lessons
- From **state-prediction-tk05-h20**: V3 with EQUAL comparison results in `[A, B, C, D+1]` (e.g., D increases by 1)
- From **valve-action-rules-based-on-comparisons**: Delta vectors are applied simultaneously to all tanks, with non-negative clamping
- From **state-prediction-tk05-h09**: Confirmed V3 EQUAL case increases D by 1 while leaving other tanks unchanged

## Execution Checklist
1. Confirm valve assignment: V3 → tanks C and D
2. Verify initial comparison: C=9 and D=9 → EQUAL
3. Apply delta vector for V3 EQUAL case: `[0, 0, 0, +1]`
4. Calculate new levels: 
   - A: 8 + 0 = 8
   - B: 8 + 0 = 8
   - C: 9 + 0 = 9
   - D: 9 + 1 = 10
5. Clamp values: All results ≥ 0, no adjustment needed

## Cautions
- Only applies to the specific valve-comparison pair (V3, EQUAL)
- Assumes no conflicting rules from other trajectories
- Does not account for unobserved cases (e.g., V3 HIGH/LOW)

Current observations and environment feedback always override this skill.