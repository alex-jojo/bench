# Valve Action Prediction Framework

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
State prediction for water tank levels after applying a valve action based on comparison cases (HIGH, EQUAL, LOW).

## Possible Strategies
1. Identify the valve and its assigned tank pair (V1: A-B, V2: B-C, V3: C-D)
2. Compare the assigned tanks to determine the case (HIGH, EQUAL, or LOW)
3. Retrieve the delta vector for the valve and comparison case from predefined rules
4. Apply the delta vector to all four tanks simultaneously
5. Clamp any negative tank levels to 0

## Retrieved Lessons
- From **valve-comparison-delta-framework**: General process for applying valve action deltas based on tank comparisons
- From **state-prediction-tk10-h01**: Confirmed V3 EQUAL case applies delta [+1, +1, 0, -1] when C = D
- From **state-prediction-tk10-h14**: Confirmed V3 EQUAL case applies delta [+1, +1, 0, -1] when C = D

## Execution Checklist
1. **Identify Valve**: Given action is V3 (assigned to tanks C and D)
2. **Determine Comparison Case**: Before state [5,8,4,4] → C=4, D=4 → EQUAL
3. **Retrieve Delta Vector**: For V3 EQUAL, delta is [+1, +1, 0, -1] (from h01 and h14)
4. **Apply Delta to All Tanks**:
   - A: 5 + 1 = 6
   - B: 8 + 1 = 9
   - C: 4 + 0 = 4
   - D: 4 - 1 = 3
5. **Clamp Negative Values**: All results are non-negative

## Cautions
- Requires explicit delta rules for each valve-comparison case
- Assumes no missing rules in the provided rule table
- Unobserved cases (e.g., V3 HIGH or LOW) require additional data
- Changes are applied atomically; partial updates are invalid

Current observations and environment feedback always override this skill.