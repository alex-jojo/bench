# Valve Action State Prediction

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict water levels in tanks A, B, C, D after opening a valve based on tank comparison states (HIGH, LOW, EQUAL) and predefined delta vectors.

## Possible Strategies
1. Identify valve and its assigned tanks
2. Compare assigned tanks to determine comparison case (HIGH, LOW, EQUAL)
3. Apply valve-specific delta vector for that comparison case
4. Clamp negative values to zero

## Retrieved Lessons
- From "valve-action-rule-application-based-on-tank-comparisons": 
  - V1 affects A and B, V2 affects B and C, V3 affects C and D
  - Delta vectors are determined by comparison case (HIGH, LOW, EQUAL)
- From "state-prediction-tk01-h15": 
  - V1 (A > B) increases A and C by 1 each
- From "state-prediction-tk01-h17": 
  - Confirms V1 (HIGH) delta vector [1, 0, 1, 0]
- From "state-prediction-tk01-h04": 
  - V1 (HIGH) increases A and C by 1

## Execution Checklist
1. Identify valve V1 (assigned to A and B)
2. Compare A (10) and B (6) → HIGH (A > B)
3. Apply delta vector [1, 0, 1, 0] to all tanks:
   - A: 10 + 1 = 11
   - B: 6 + 0 = 6
   - C: 4 + 1 = 5
   - D: 8 + 0 = 8
4. Clamp any negative values to zero (not needed here)

## Cautions
- Delta vectors are specific to comparison cases and may vary between scenarios
- Assumes only one valve is opened at a time
- Requires accurate comparison case identification

Current observations and environment feedback always override this skill.