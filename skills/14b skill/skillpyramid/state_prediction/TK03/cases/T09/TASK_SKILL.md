# Valve Action State Prediction

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict water level changes in tanks A-D when a valve (V1, V2, V3) is opened, based on pairwise comparisons between connected tanks (HIGH, EQUAL, LOW).

## Possible Strategies
1. Identify valve assignment (V1: A-B, V2: B-C, V3: C-D)
2. Compare connected tanks to determine case (HIGH, EQUAL, LOW)
3. Apply predefined delta vector for valve and comparison case
4. Clamp all resulting levels to zero if negative

## Retrieved Lessons
- From state-prediction-tk03-h07: When V2 is opened and B > C (HIGH), D increases by 1
- From state-prediction-tk03-h01: V2 HIGH case consistently applies [0, 0, 0, +1] delta
- From state-prediction-tk03-h18: V2 LOW case uses different delta but not applicable here

## Execution Checklist
1. Confirm valve is V2 (connected to B and C)
2. Verify comparison case: B=9 > C=5 → HIGH
3. Apply delta vector [0, 0, 0, +1] to all tanks
   - A: 4 + 0 = 4
   - B: 9 + 0 = 9
   - C: 5 + 0 = 5
   - D: 7 + 1 = 8
4. Clamp any negative values to zero (not needed here)

## Cautions
- Requires accurate comparison case identification
- Assumes no floating-point values
- Delta vectors must be predefined for each valve-comparison case
- Only one valve opens at a time

Current observations and environment feedback always override this skill.