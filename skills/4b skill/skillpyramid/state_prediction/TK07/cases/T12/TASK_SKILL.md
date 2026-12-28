# Valve-Driven Tank Level Prediction

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict tank levels after activating a valve based on comparison cases and fixed delta vectors.

## Possible Strategies
1. Identify the valve (V1: A/B, V2: B/C, V3: C/D).
2. Determine the comparison case (HIGH, EQUAL, LOW) between the valve's assigned tanks.
3. Retrieve the delta vector for the valve and comparison case.
4. Apply the delta vector to all four tanks simultaneously.
5. Clamp negative values to zero.

## Retrieved Lessons
- **V3 (C/D) in EQUAL case**: Delta vector `[0, +1, +1, 0]` (from state-prediction-tk07-h11).
- **Delta application**: All tanks are updated simultaneously, even if the valve affects only two tanks.
- **Clamping**: Resulting levels are set to zero if negative.

## Execution Checklist
- **Valve Identification**: Confirm the valve is V3 (C/D).
- **Comparison Case**: Verify the comparison is EQUAL (C = D).
- **Delta Vector**: Use `[0, +1, +1, 0]` for V3 in EQUAL.
- **Apply Deltas**: 
  - A: 9 + 0 = 9
  - B: 5 + 1 = 6
  - C: 7 + 1 = 8
  - D: 7 + 0 = 7
- **Clamp Values**: All values are non-negative, so no changes needed.

## Cautions
- Assumes delta vectors are fixed per valve and comparison case.
- No negative values allowed; clamp to zero if necessary.
- Unresolved cases (e.g., V3 in EQUAL) may require further evidence.