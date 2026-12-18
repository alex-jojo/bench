# Button Press Track Prediction

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predicts the track map after pressing a button, classifying the inspection pair's relationship before the press.

## Possible Strategies
1. Identify the inspection pair's pre-press relationship (direct/indirect/disconnected) using track presence checks.
2. Apply the button's toggle effect based on the relationship classification.
3. Update the track map by adding/removing the target track.

## Retrieved Lessons
- **state-prediction-r10-h05**: K1 toggles AB based on presence. If AB is present (direct), remove it; if absent (disconnected), add it.
- **track-toggle-via-inspection-pairs**: Relationship classification determines toggle operation. Disconnected → add track, direct → remove track.
- **state-prediction-r10-h02**: Track presence checks validate initial state. AB is present in the initial tracks, so pre-press relationship is **direct**.

## Execution Checklist
1. **Check Initial Track State**: Confirm AB is present in the initial tracks (`before` contains "AB").
2. **Classify Pre-Press Relationship**: 
   - Since AB exists, classify as **direct**.
3. **Apply K1 Action**: 
   - Remove AB track (toggles direct → disconnected).
4. **Predict Post-Press Map**: 
   - Remove AB from the initial tracks. Resulting tracks: AC, AD, AE, BC, BD, BE, CD.

## Cautions
- Assumes consistent button behavior across states. If AB were absent, K1 would add it.
- Relies on accurate initial track state observation. If AB is missing, classification changes.
- Does not account for indirect connections or dynamic state changes beyond single button press.

Current observations and environment feedback always override this skill.