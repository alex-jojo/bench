# Valve Action Prediction

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
State prediction for water levels after valve action based on comparison cases (HIGH, EQUAL, LOW).

## Possible Strategies
1. Identify the valve's assigned tanks (V1: A-B, V2: B-C, V3: C-D)
2. Determine the comparison case (HIGH, EQUAL, LOW) between the assigned tanks
3. Apply the pre-defined change vector for the valve and comparison case
4. Clamp negative values to zero

## Retrieved Lessons
- From **state-prediction-tk09-h18**: V1 in LOW (A < B) applies `[0, -1, 0, 0]` (decreases B by 1)
- From **state-prediction-tk09-h13**: V1 in HIGH (A > B) applies `[0, -1, +1, +1]` (decreases B, increases C/D)
- From **state-prediction-tk09-h09**: V1 in LOW (A < B) applies `[0, -1, -1, 0]` (decreases B/C)
- From **state-prediction-tk09-h04**: V1 in LOW (A < B) applies `[0, -1, -1, 0]` (decreases B/C)

## Execution Checklist
1. Confirm valve assignment: V1 affects tanks A and B
2. Compare A (3) and B (6) → LOW (A < B)
3. Apply change vector for V1 in LOW case:
   - From **state-prediction-tk09-h18**: `[0, -1, 0, 0]`
   - From **state-prediction-tk09-h09/h04**: `[0, -1, -1, 0]`
4. Resolve conflicting rules: Use **state-prediction-tk09-h18** as primary evidence (directly matches task parameters)
5. Apply `[0, -1, 0, 0]` to before state [3,6,2,3] → [3,5,2,3]
6. Clamp negative values (none needed in this case)

## Cautions
- Conflicting rules exist for V1 in LOW case (some skills show C change)
- Requires explicit rule table for definitive delta values
- Assumes no cross-tank interactions beyond valve's assigned pair
- Unresolved cases (EQUAL, HIGH for V1) require additional data

Current observations and environment feedback always override this skill.