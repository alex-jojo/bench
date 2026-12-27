# Valve V3 Low Comparison Prediction

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict tank levels after opening V3 with a LOW comparison case (C < D) using predefined delta vectors.

## Possible Strategies
1. **Identify Valve**: Confirm the active valve is V3 (assigned to tanks C and D).
2. **Compare Tanks**: Evaluate the comparison case (LOW) for tanks C and D.
3. **Apply Delta Vector**: Use the delta vector for V3 in LOW case: `[0, 0, -1, +1]`.
4. **Update Tanks**: Apply the delta vector to all four tanks simultaneously, clamping negative values to zero.

## Retrieved Lessons
- **Delta Vector for V3 LOW**: `[0, 0, -1, +1]` (from state-prediction-tk01-h02, state-prediction-tk01-h16, state-prediction-tk01-h13).
- **Comparison Case Analysis**: LOW means C < D, so apply the specific delta for this case.
- **Simultaneous Updates**: All four tanks are updated with the same delta vector, even if only two are involved.

## Execution Checklist
1. **Confirm Valve**: Verify the action is V3.
2. **Check Comparison**: Ensure C (3) < D (8) for LOW case.
3. **Apply Delta**: Use `[0, 0, -1, +1]` for all tanks.
4. **Clamp Values**: Ensure no tank level goes below zero (none required here).

## Cautions
- Requires access to delta rule table for other comparison cases.
- Assumes comparison case analysis follows [C,D] pairing for V3.
- No concrete commands are executed; this skill provides logical steps for prediction.