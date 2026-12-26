# Predict Track Toggle After Press

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
State prediction for track maps after a button press, focusing on toggling the assigned inspection pair track based on pre-press connectivity.

## Possible Strategies
1. Identify the button's assigned inspection pair (AB for K1)
2. Check if the pair's track exists in the initial state
3. Toggle the track's presence (add if absent, remove if present)
4. Classify the pair's relationship before the press (direct/indirect/disconnected)

## Retrieved Lessons
- **button-toggle-inspection-pair-track**: Toggle track between inspection pair based on pre-press connectivity. If direct, remove; if indirect/disconnected, add.
- **state-prediction-r08-h18**: Confirmed K1 toggles AB track based on connectivity state.
- **state-prediction-r08-h01**: Observed K1 removes AB when present and adds AB when absent.

## Execution Checklist
1. **Identify inspection pair**: For K1, the pair is AB.
2. **Check initial track state**:
   - Current tracks: AB, AC, AD, AE, BC, BD, CD
   - AB is present in the initial state.
3. **Classify pre-press relationship**:
   - Direct (AB exists).
4. **Toggle the track**:
   - Remove AB from the track list.
5. **Maintain all other tracks**:
   - AC, AD, AE, BC, BD, CD remain unchanged.

## Cautions
- Ensure only the assigned pair's track (AB) is modified.
- Verify that no other tracks are added or removed.
- Confirm the classification of the pair's relationship is based solely on the initial state.

Current observations and environment feedback always override this skill.