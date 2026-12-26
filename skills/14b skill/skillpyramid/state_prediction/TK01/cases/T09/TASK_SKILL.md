# Valve Action State Prediction

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict water levels in tanks A, B, C, D after opening a specific valve (V1, V2, or V3) based on tank comparison states (HIGH, LOW, EQUAL) and predefined delta vectors.

## Possible Strategies
1. Identify the valve (V1: A-B, V2: B-C, V3: C-D)
2. Compare assigned tanks to determine comparison case (HIGH, LOW, EQUAL)
3. Apply valve-specific delta vector for the observed comparison case
4. Clamp negative values to zero

## Retrieved Lessons
- From **valve-action-rule-application-based-on-tank-comparisons**: The procedural framework for identifying valves, comparing tanks, and applying delta vectors.
- From **state-prediction-tk01-h15**: V2 in LOW comparison case decreases B by 1, increases C by 1, and decreases D by 1 (evidence: before [8,4,8,9] → [8,3,9,8]).
- From **state-prediction-tk01-h17**: V2 in LOW comparison case decreases B by 1 and increases C by 1, but evidence shows D also decreases by 1 (corrected from skill description).

## Execution Checklist
1. **Identify valve**: V2 (assigned to B and C)
2. **Compare tanks**: B (2) < C (5) → LOW
3. **Apply delta vector**:
   - A: 0
   - B: -1
   - C: +1
   - D: -1
4. **Calculate new levels**:
   - A: 9 + 0 = 9
   - B: 2 - 1 = 1
   - C: 5 + 1 = 6
   - D: 4 - 1 = 3
5. **Clamp negatives**: All values are non-negative

## Cautions
- Delta vectors depend on observed comparison cases; untested cases may require additional validation.
- Ensure delta vectors are consistent with trajectory evidence (e.g., V2 LOW decreases D by 1, not 0 as previously described in some skills).
- Always clamp negative levels to zero after applying changes.

Current observations and environment feedback always override this skill.