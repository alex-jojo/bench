# Track Toggle Prediction

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
State prediction for track maps after a single button press, focusing on the inspection pair relationship (direct, indirect, disconnected) to determine track toggling.

## Possible Strategies
1. Analyze current track configuration for the inspection pair (BE for K3)
2. Classify relationship as direct/indirect/disconnected
3. Apply toggle: remove track if direct, add track if indirect/disconnected
4. Maintain all other tracks unchanged

## Retrieved Lessons
- Button-press-track-toggle-based-on-relationship: Confirmed that K3 toggles BE track based on pre-press connectivity status (direct → remove, indirect/disconnected → add)
- State-prediction-r09-h10: Validated K3's behavior in multiple steps (e.g., Step 6: BE direct → removed)
- State-prediction-r09-h16: Confirmed K3's consistent toggling of BE track when present

## Execution Checklist
1. Verify inspection pair (BE) has direct connection in current tracks
   - Current tracks include BE → direct relationship
2. Apply toggle: remove BE track
3. Maintain all other tracks (AB, AC, AE, BC, BD, CD, CE, DE)
4. Confirm no other tracks are modified (unlike anomalous K2 cases)

## Cautions
- Button effect depends on pre-press state (same action may have different effects in different states)
- Verify initial connectivity status before applying toggle
- Anomalies exist in other buttons (e.g., K2 modifying non-assigned tracks), but K3 shows consistent BE toggling

Current observations and environment feedback always override this skill.