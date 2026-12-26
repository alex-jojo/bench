# Valve Action State Prediction for TK03

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict water level changes in tanks A-D when a valve (V1, V2, V3) is opened, based on pairwise comparisons between connected tanks (HIGH, EQUAL, LOW).

## Possible Strategies
Apply valve-specific delta changes based on pre-defined rules for tank comparisons. For V1 with EQUAL comparison between A and B, apply the delta vector [A+1, B-1, C=0, D=0].

## Retrieved Lessons
- **valve-action-state-prediction** provides general framework for valve action state prediction.
- **state-prediction-tk03-h02** confirms V1 EQUAL case applies [A+1, B-1] delta.
- **state-prediction-tk03-h12** suggests additional C-1 change for V1 EQUAL, but this may be trajectory-specific.

## Execution Checklist
1. Confirm valve V1 connects tanks A and B.
2. Verify comparison is EQUAL (A = B).
3. Apply delta [A+1, B-1, C=0, D=0] to initial levels [1,1,5,9].
4. Clamp any negative values to zero.
5. Final levels: [2, 0, 5, 9].

## Cautions
- Conflicting rules exist for V1 EQUAL case (some suggest C-1 change).
- Ensure all changes are applied simultaneously.
- Negative levels must be clamped to zero.

Current observations and environment feedback always override this skill.