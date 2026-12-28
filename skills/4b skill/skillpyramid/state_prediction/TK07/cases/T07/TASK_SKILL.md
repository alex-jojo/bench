# Valve-Driven Tank Level Prediction

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict tank levels after opening a single valve based on comparison between assigned tanks and predefined delta vectors.

## Possible Strategies
1. Identify the active valve (V1: A/B, V2: B/C, V3: C/D)
2. Compare the two tanks controlled by the valve (HIGH, EQUAL, LOW)
3. Retrieve delta vector for the valve and comparison case from validated rules
4. Apply delta vector to all four tanks simultaneously
5. Clamp negative values to zero

## Retrieved Lessons
- V3 (C/D) in EQUAL case: Delta [0, +1, +1, 0] (from state-prediction-tk07-h11)
- Delta vectors apply to all four tanks even when valves control only two
- Comparison between assigned tanks determines delta vector
- Clamp values to zero after applying deltas

## Execution Checklist
1. Confirm valve is V3 (C/D)
2. Verify comparison is EQUAL (C = D)
3. Apply delta vector [0, +1, +1, 0] to all tanks
4. Calculate new levels:
   - A: 8 + 0 = 8
   - B: 7 + 1 = 8
   - C: 8 + 1 = 9
   - D: 8 + 0 = 8
5. Ensure all values are nonnegative

## Cautions
- Delta vectors may vary between trajectories; use the most specific rule for the comparison case
- Environment feedback may override calculated results
- Conflicting rules in retrieved skills suggest need for further validation
- Delta vectors include changes to unassigned tanks as per observed patterns