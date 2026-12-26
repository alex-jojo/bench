# Valve Action Prediction for Tank Levels

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict the four-tank water levels [A, B, C, D] after opening a specified valve (V1, V2, or V3) based on pairwise comparisons between connected tanks and predefined delta vectors.

## Possible Strategies
1. Identify the valve and its connected tank pair (V1: A-B, V2: B-C, V3: C-D)
2. Compare the connected tanks to determine the relationship (HIGH, EQUAL, LOW)
3. Retrieve the delta vector for the valve-comparison pair from the rule table
4. Apply the delta vector to all four tanks simultaneously
5. Clamp any negative values to zero

## Retrieved Lessons
- From **valve-action-rules-based-on-comparisons**: Delta vectors depend on valve and comparison case, with changes applied simultaneously to all tanks.
- From **state-prediction-tk05-h20**: V1 with EQUAL comparison produces delta [A-1, B, C, D] (e.g., A=5→4, B=5→5).
- From **state-prediction-tk05-h10**: Changes can affect tanks not directly tied to the valve (e.g., B in V3's LOW case).

## Execution Checklist
1. Confirm the specified valve (V1) and its connected tanks (A and B)
2. Verify the comparison case (EQUAL) by comparing A and B levels (1 and 1)
3. Retrieve the delta vector for V1-EQUAL from the rule table: [A-1, B, C, D]
4. Apply delta to all tanks:
   - A: 1 + (-1) = 0
   - B: 1 + 0 = 1
   - C: 4 + 0 = 4
   - D: 7 + 0 = 7
5. Clamp any negative values to zero (none needed here)

## Cautions
- Requires explicit rule table for valve-comparison mappings (not provided in this task)
- Assumes no cross-valve interactions (only the specified valve opens)
- Zero-bound clamping must be explicitly applied to prevent negative levels

Current observations and environment feedback always override this skill.