# Track Toggle Prediction for K1

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict the track configuration after pressing K1 (AB pair) by toggling the AB track based on its pre-press connectivity state.

## Possible Strategies
1. Check initial presence of AB track
2. Apply toggle logic: remove if direct, add if indirect/disconnected
3. Maintain all other tracks unchanged
4. Classify AB relationship before toggle

## Retrieved Lessons
- From "button-toggle-inspection-pair-track": Toggle the inspection pair's track based on pre-press connectivity (direct → remove, indirect/disconnected → add)
- From "state-prediction-r08-h01": K1 toggles AB track (add if absent, remove if present)
- From "state-prediction-r08-h04": Confirmed K1 removes AB when direct (present) and adds when disconnected

## Execution Checklist
1. **Pre-Press Analysis**:
   - Confirm AB is present in initial tracks: [AB, AC, AD, AE, BC, BD, BE, DE]
   - Classify AB relationship: "direct" (track exists between A and B)

2. **Toggle Operation**:
   - Since AB is direct (present), remove AB track
   - All other tracks remain unchanged

3. **Post-Press Configuration**:
   - Final tracks: [AC, AD, AE, BC, BD, BE, DE]
   - AB relationship before press: "direct"

## Cautions
- Ensure only AB track is modified; no other tracks should change
- Verify classification matches initial state before toggle
- This logic applies only to K1's assigned pair (AB)
- Anomalies (e.g., K2 affecting non-CD tracks) are noted but do not invalidate this rule

Current observations and environment feedback always override this skill.