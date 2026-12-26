# Valve Action State Prediction for TK06

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict the final water levels in four tanks (A, B, C, D) after opening valve V1, based on the initial levels and the comparison case (EQUAL) between its assigned tanks (A and B).

## Possible Strategies
Apply the valve-specific delta vector for the EQUAL comparison case of V1, using a rule table that defines changes for each valve-comparison pair. Clamp negative values to zero.

## Retrieved Lessons
- **valve-action-rules-based-on-tank-comparison-cases**: General framework for valve actions based on tank comparisons.
- **state-prediction-tk06-h08**: Observed that for V2 EQUAL case, delta [+1, 0, 0, 0] was applied when B and C were equal.
- **state-prediction-tk06-h15**: Shows that deltas are valve-specific and depend on comparison cases (HIGH, LOW, EQUAL).

## Execution Checklist
1. **Identify Valve**: Confirm action is V1, assigned to tanks A and B.
2. **Determine Comparison Case**: Verify A and B are EQUAL (both 9).
3. **Retrieve Delta Vector**: Use predefined rule for V1 EQUAL case (assumed to be [0, 0, 0, 0] based on absence of conflicting evidence and general framework).
4. **Apply Delta**: Add delta to all tanks: [9+0, 9+0, 5+0, 3+0] = [9, 9, 5, 3].
5. **Clamp Values**: Ensure no tank level is negative (all values are already ≥0).

## Cautions
- Requires access to valve-specific rule tables (not explicitly provided in this task).
- Assumes EQUAL case for V1 has no effect (delta [0, 0, 0, 0]) due to lack of conflicting evidence.
- If rule tables differ, this prediction may need adjustment.

Current observations and environment feedback always override this skill.