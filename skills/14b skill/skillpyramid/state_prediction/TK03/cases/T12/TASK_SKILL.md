# Valve Action State Prediction

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
State prediction for water level changes in tanks A-D when a valve (V1, V2, V3) is opened, based on pairwise comparisons between connected tanks (HIGH, EQUAL, LOW).

## Possible Strategies
1. Identify valve and connected tank pairs (V1: A-B, V2: B-C, V3: C-D)
2. Compare connected tanks to determine case (HIGH, EQUAL, LOW)
3. Apply predefined delta vector for valve-comparison case
4. Clamp all resulting levels to zero if negative

## Retrieved Lessons
- From state-prediction-tk03-h03: V3 in HIGH (C > D) case decreases C by 1
- From state-prediction-tk03-h07: V3 in HIGH (C > D) case decreases C by 1
- From valve-action-state-prediction: V3 HIGH case uses delta [0, 0, -1, 0]

## Execution Checklist
1. Confirm valve is V3 (connected to C and D)
2. Verify comparison case is HIGH (C > D)
3. Apply delta vector [0, 0, -1, 0] to [A, B, C, D]
4. Clamp any negative values to 0
5. Return final state [A', B', C', D']

## Cautions
- Only applies to V3 with C > D comparison
- Assumes no other valves are active
- Does not handle untested cases (EQUAL, LOW for V3)

Current observations and environment feedback always override this skill.