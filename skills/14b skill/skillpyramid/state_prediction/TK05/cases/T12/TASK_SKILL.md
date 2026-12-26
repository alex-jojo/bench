# Valve Action State Prediction

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict four-tank water levels after opening a specified valve (V1, V2, or V3) based on predefined delta vectors that depend on pairwise comparisons between assigned tanks (HIGH, EQUAL, LOW).

## Possible Strategies
1. Identify valve assignment (V1: A-B, V2: B-C, V3: C-D)
2. Compare assigned tanks to determine relationship (HIGH, EQUAL, LOW)
3. Retrieve delta vector from rule table for valve-comparison pair
4. Apply delta to all four tanks simultaneously
5. Clamp negative values to zero

## Retrieved Lessons
- **valve-action-rules-based-on-comparisons**: Establishes general framework for conditional delta application based on pairwise comparisons.
- **state-prediction-tk05-h20**: Confirms V1's EQUAL case delta [-1, 0, 0, 0] but notes V1's LOW case is unobserved in this skill.
- **state-prediction-tk05-h17**: Observes V1 LOW case applies delta [-1, 0, +1, 0] (A-1, B-0, C+1, D-0).
- **state-prediction-tk05-h13**: Confirms V1 LOW case uses delta [-1, 0, +1, 0].

## Execution Checklist
1. Validate valve assignment (V1: A-B)
2. Confirm comparison case (LOW: A < B)
3. Apply delta vector [-1, 0, +1, 0] to [A, B, C, D]
4. Calculate new levels:
   - A: 4 - 1 = 3
   - B: 9 + 0 = 9
   - C: 8 + 1 = 9
   - D: 2 + 0 = 2
5. Clamp any negative values to zero (not needed here)

## Cautions
- V1's LOW case rules come from multiple trajectories (h13, h17) but not h20.
- No evidence exists for V1's HIGH or EQUAL cases in this context.
- Always verify delta vectors against observed rules for the specific valve-comparison pair.

Current observations and environment feedback always override this skill.