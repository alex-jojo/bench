# Valve State Prediction for V2 with EQUAL Comparison

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict water levels after opening valve V2 when the comparison between connected tanks B and C is EQUAL, applying predefined delta vectors and clamping negative values to zero.

## Possible Strategies
Apply the valve-specific delta vector for V2's EQUAL case, derived from tested rules in trajectory H02, to all four tanks simultaneously.

## Retrieved Lessons
- **valve-delta-application**: Core logic for applying delta vectors and clamping negatives.
- **state-prediction-tk02-h02**: Defines V2's EQUAL case delta as `[0, 0, +1, -1]`.

## Execution Checklist
1. **Identify valve**: Confirm the action is V2 (connected to B and C).
2. **Determine comparison case**: Verify B and C levels are EQUAL (4 and 4 in this case).
3. **Retrieve delta vector**: Use `[0, 0, +1, -1]` for V2's EQUAL case.
4. **Apply delta to all tanks**:
   - A: 6 + 0 = 6
   - B: 4 + 0 = 4
   - C: 4 + 1 = 5
   - D: 1 + (-1) = 0
5. **Clamp negatives**: No negative values in this case.

## Cautions
- Assumes predefined delta rules for V2's EQUAL case are accurate (as per trajectory H02).
- If no rule exists for the observed comparison case, prediction is invalid.
- Clamping to zero may mask unintended negative changes.

Current observations and environment feedback always override this skill.