# Valve Action Prediction Framework

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
State prediction for water level changes after applying a valve action based on tank comparisons (HIGH, EQUAL, LOW).

## Possible Strategies
1. Identify the valve and its assigned tank pair (V2: B-C)
2. Determine the comparison case (LOW: B < C)
3. Retrieve the delta vector for V2 LOW from predefined rules
4. Apply the delta vector to all four tanks simultaneously
5. Clamp any negative tank levels to 0

## Retrieved Lessons
- From **valve-comparison-delta-framework**: Core logic for delta application requires identifying the valve, determining the comparison case, retrieving the delta vector, and applying changes atomically.
- From **state-prediction-tk10-h07**: When V2 is opened and B < C (LOW), D increases by 1. Observed transitions show D increases by 1 in multiple examples.
- From **state-prediction-tk10-h14**: Confirms that V2 LOW case requires applying deltas atomically to all tanks, with no changes to A, B, or C.

## Execution Checklist
1. Confirm valve is V2 (assigned to B and C)
2. Verify comparison case is LOW (B < C)
3. Apply delta vector [0, 0, 0, +1] to all four tanks
4. Calculate new levels: [8+0, 6+0, 7+0, 10+1] = [8, 6, 7, 11]
5. Clamp any negative values to 0 (not needed here)

## Cautions
- Requires explicit delta rules for each valve-comparison case (only V2 LOW is confirmed here)
- Assumes no cross-tank dependencies beyond valve assignment
- Must apply all changes simultaneously; partial updates are invalid
- Unobserved cases (e.g., V2 HIGH or EQUAL) require additional data

Current observations and environment feedback always override this skill.