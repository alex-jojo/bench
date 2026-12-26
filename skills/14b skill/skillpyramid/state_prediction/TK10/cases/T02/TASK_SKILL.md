# Valve Action Prediction for Tank Levels

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
State prediction for water levels after opening a valve (V1, V2, or V3) based on comparison cases (HIGH, EQUAL, LOW) and predefined delta rules.

## Possible Strategies
1. Identify the valve and its assigned tank pair (V1: A-B, V2: B-C, V3: C-D)
2. Compare the assigned tanks to determine the case (HIGH, EQUAL, or LOW)
3. Retrieve the delta vector for the valve and comparison case from predefined rules
4. Apply the delta vector to all four tanks simultaneously
5. Clamp any negative tank levels to 0

## Retrieved Lessons
- **valve-comparison-delta-framework**: Provides core logic for delta application, emphasizing atomic updates and non-negative clamping.
- **state-prediction-tk10-h14**: Confirms V2 (B-C) HIGH case delta as `[+1, -1, 0, -1]` (A+1, B-1, C unchanged, D-1).
- **state-prediction-tk10-h01**: Validates V2 HIGH case delta consistency across multiple trajectories.

## Execution Checklist
1. **Identify Valve**: Confirm action is V2 (assigned to B and C).
2. **Determine Comparison Case**: 
   - B = 8, C = 4 → B > C → Case = HIGH.
3. **Retrieve Delta Vector**: 
   - From rules: V2 HIGH → `[+1, -1, 0, -1]`.
4. **Apply Delta to All Tanks**:
   - A: 6 + 1 = 7
   - B: 8 - 1 = 7
   - C: 4 + 0 = 4
   - D: 5 - 1 = 4
5. **Clamp Negatives**: All values ≥ 0, no clamping needed.

## Cautions
- Requires explicit delta rules for each valve-comparison case (not all cases are tested in retrieved skills).
- Assumes simultaneous application of deltas; partial updates are invalid.
- Unobserved cases (e.g., V2 EQUAL or LOW) require additional data before application.

Current observations and environment feedback always override this skill.