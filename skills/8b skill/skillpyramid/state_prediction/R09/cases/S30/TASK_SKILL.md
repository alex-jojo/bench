# Track Map Prediction for K3 Button Press

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict the track map after pressing K3 by determining the pre-press relationship of the inspection pair BE and applying the button's edit rule.

## Possible Strategies
1. **Identify Pre-Press Relationship**: Check if BE has a direct track, indirect connection, or is disconnected.
2. **Apply K3 Rule**: If BE is present (direct), remove it. If absent, add it.
3. **Update Track Map**: Remove/ADD BE and retain all other tracks.

## Retrieved Lessons
- **K3 Rule**: Pressing K3 toggles the BE track (state-prediction-r09-h17).
- **Relationship Classification**: BE's pre-press state determines the edit (state-prediction-r09-h11).
- **Track Stability**: All tracks except BE remain unchanged (state-prediction-r09-h01).

## Execution Checklist
- **Verify Current Tracks**: Confirm BE is present in the initial map.
- **Determine Relationship**: Since BE is directly connected, the relationship is **direct**.
- **Apply Edit**: Remove BE track as per K3's toggle rule.
- **Final Map**: All tracks except BE remain unchanged.

## Cautions
- Assumes K3 only affects BE; no indirect effects on other tracks.
- Valid only if the initial track state matches the observed configuration.
- Overrides if environment feedback indicates additional changes.

Current observations and environment feedback always override this skill.