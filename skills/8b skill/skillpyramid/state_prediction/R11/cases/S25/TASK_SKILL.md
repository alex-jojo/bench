# Predict Track Map After Pressing K3

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict the track map state after pressing K3 (BE inspection pair) by classifying the pre-press relationship and applying the button's track toggle.

## Possible Strategies
1. Classify the pre-press relationship between B and E using the track-relationship-classifier.
2. Apply K3's action (add/remove BE track) based on the classification.
3. Predict the resulting track map state after the toggle.

## Retrieved Lessons
- **state-prediction-r11-h18**: If BE track is absent and no path exists, classify as "disconnected" and add BE.
- **state-prediction-r11-h09**: Toggle BE track based on classification (add if disconnected, remove if direct).
- **state-prediction-r11-h14**: Use pre-press classification to determine track toggle for inspection pair BE.

## Execution Checklist
- **Classify Relationship**: Confirm initial tracks are empty (no tracks present).
- **Pre-Press Relationship**: Since no tracks exist, B and E are disconnected.
- **Apply K3 Action**: Add BE track (no direct/indirect path exists).
- **Post-Press State**: BE track is now present, creating a direct connection between B and E.

## Cautions
- Assumes initial empty track state; may fail if tracks exist but are not listed.
- The inspection pair (BE) does not directly map to the track edited (BE in this case).
- Ensure no other tracks are present that could alter connectivity.

Current observations and environment feedback always override this skill.