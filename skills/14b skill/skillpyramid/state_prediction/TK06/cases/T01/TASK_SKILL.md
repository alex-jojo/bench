# Valve Action Prediction for TK06

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict the four-tank water levels after opening a specific valve (V1, V2, or V3) based on tank comparison cases (HIGH, LOW, EQUAL) and predefined delta vectors.

## Possible Strategies
1. Identify valve assignment (V1: A/B, V2: B/C, V3: C/D)
2. Compare assigned tanks to determine case (HIGH, LOW, EQUAL)
3. Apply valve-specific delta vector for the identified case
4. Clamp all tank levels to ≥0 after applying delta

## Retrieved Lessons
- **valve-action-rules-based-on-tank-comparison-cases**: Defines the general process for determining tank level changes based on comparison cases.
- **state-prediction-tk06-h05**: Confirms V2 HIGH case uses delta [0, 0, +1, -1] (B/C comparison, B > C).
- **state-prediction-tk06-h15**: Validates V2 HIGH case behavior with consistent delta application.

## Execution Checklist
1. **Identify valve**: V2 is assigned to tanks B and C.
2. **Determine comparison case**: Given "HIGH" indicates B > C (7 > 6 in [8,7,6,7]).
3. **Apply delta vector**: For V2 HIGH, use [0, 0, +1, -1] (from h05 and h15).
4. **Calculate new levels**:
   - A: 8 + 0 = 8
   - B: 7 + 0 = 7
   - C: 6 + 1 = 7
   - D: 7 + (-1) = 6
5. **Clamp values**: All results (8, 7, 7, 6) are ≥0.

## Cautions
- Requires access to valve-specific delta rules (not explicitly provided in this task).
- Assumes no concurrent valve operations (only V2 is active).
- Depends on accurate initial state observation (e.g., [8,7,6,7] and "HIGH" case).

Current observations and environment feedback always override this skill.