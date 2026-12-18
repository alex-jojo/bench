# Track Map Prediction After Button Press

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict the track map after pressing K3 by evaluating the pre-press relationship of the BE inspection pair and applying the button's edit.

## Possible Strategies
1. Classify the pre-press relationship between B and E using the current track configuration.
2. Apply the K3 button's effect based on the relationship classification.
3. Update the track map by toggling the relevant track.

## Retrieved Lessons
- **state-prediction-r11-h18**: If BE track is present, classify as "direct" and remove it.
- **state-prediction-r11-h05**: K3 adds AE when disconnected, removes BE when direct.
- **state-prediction-r11-h09**: Direct relationship triggers removal of BE.

## Execution Checklist
- **Check Current Tracks**: Confirm BE is present in the initial state.
- **Classify Relationship**: Since BE exists, pre-press relationship is "direct".
- **Apply K3 Action**: Remove BE track as it is directly connected.
- **Update Track Map**: Remove BE from the list of tracks.

## Cautions
- Assumes the same button relationship always triggers the same edit.
- Requires accurate pre-press relationship classification.
- Only evaluates the current map state; does not predict future changes.

Current observations and environment feedback always override this skill.