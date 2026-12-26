# Valve Action State Prediction

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
State prediction for water level changes in tanks A-D when a valve (V1, V2, V3) is opened, based on pairwise comparisons between connected tanks (HIGH, EQUAL, LOW).

## Possible Strategies
1. Identify valve's connected tanks (V1: A-B, V2: B-C, V3: C-D)
2. Determine comparison state (HIGH, EQUAL, LOW) between connected tanks
3. Apply pre-defined delta vector from rule table for valve and comparison case
4. Clamp negative values to zero after simultaneous updates

## Retrieved Lessons
- From state-prediction-tk03-h01: V1 in LOW case (A < B) applies delta [0, +1, 0, -1] (B+1, D-1)
- From state-prediction-tk03-h18: V1 in LOW case shows B increases and D decreases
- From state-prediction-tk03-h20: V1 in LOW case confirms B+1 and D-1 (with clamping if needed)

## Execution Checklist
1. Confirm valve is V1 and connected tanks are A and B
2. Verify comparison is LOW (A < B) with initial values [4, 10, 1, 4]
3. Apply delta vector [0, +1, 0, -1] to all tanks simultaneously:
   - A: 4 + 0 = 4
   - B: 10 + 1 = 11
   - C: 1 + 0 = 1
   - D: 4 + (-1) = 3
4. Clamp any negative values to 0 (not needed here)
5. Return final state [4, 11, 1, 3]

## Cautions
- Requires accurate identification of valve and comparison case
- Delta vectors must be applied to all tanks simultaneously
- Negative levels must be clamped to 0
- Rules are deterministic but may require refinement for untested scenarios

Current observations and environment feedback always override this skill.