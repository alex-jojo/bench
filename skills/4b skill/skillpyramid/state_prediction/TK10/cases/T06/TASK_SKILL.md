# Valve Delta Application

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict the resulting levels of all four tanks after activating a specific valve based on a comparison case between its assigned tanks.

## Possible Strategies
1. Identify the valve and its assigned tanks (V1: A/B, V2: B/C, V3: C/D).
2. Determine the comparison case (HIGH, EQUAL, or LOW) between the valve's assigned tanks.
3. Retrieve the fixed delta vector for the valve and comparison case from the rule table.
4. Apply the delta vector to all four tanks simultaneously, clamping negative values to zero.

## Retrieved Lessons
- **Valve Assignment**: V3 affects tanks C and D (state-prediction-tk10-h04).
- **Comparison Case**: HIGH (C > D) corresponds to a delta vector [0, 0, -1, 0] (state-prediction-tk10-h19).
- **Delta Application**: Updates to all tanks occur simultaneously, with clamping to zero if negative (problem description).

## Execution Checklist
- **Valve Identification**: Confirm the active valve is V3.
- **Comparison Case**: Verify C (7) > D (5) → HIGH.
- **Delta Vector**: Use [0, 0, -1, 0] for V3 HIGH.
- **Tank Updates**:
  - A: 7 + 0 = 7
  - B: 3 + 0 = 3
  - C: 7 + (-1) = 6
  - D: 5 + 0 = 5
- **Zero Clamping**: All values are non-negative, so no changes needed.

## Cautions
- Delta vectors depend on rule tables; conflicts in retrieved skills (e.g., V3 EQUAL case) may require further validation.
- Always prioritize the comparison case between the valve's assigned tanks.
- Current observations and environment feedback always override this skill.