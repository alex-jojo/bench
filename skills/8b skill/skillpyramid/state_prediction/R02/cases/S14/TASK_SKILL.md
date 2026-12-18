# Button Press Track Prediction

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict the track map after pressing a button by analyzing inspection pairs and pre-press connectivity states.

## Possible Strategies
1. Identify the inspection pair assigned to the button (K3 → BE)
2. Determine pre-press relationship type (direct/indirect/disconnected) for BE pair
3. Apply toggle operation to BE track based on current state
4. Predict resulting track map configuration

## Retrieved Lessons
- **button-toggle-inspection-track**: Toggles the inspection pair track (BE) based on presence. If present, removal occurs; if absent, addition occurs.
- **state-prediction-r02-h11**: K3 adds DE only when BE relationship is indirect. In this case, BE is directly connected (track exists), so K3 removes BE.
- **state-prediction-r02-h06**: Track presence directly affects button behavior. Since BE is present, pressing K3 removes it.

## Execution Checklist
1. **Identify Inspection Pair**: K3 is assigned to BE.
2. **Check Track Presence**: BE is present in current tracks.
3. **Determine Pre-Press Relationship**: Direct (track exists).
4. **Apply Toggle Operation**: Remove BE track.
5. **Update Track Map**: Remove BE from current tracks.
6. **Classify Post-Press Relationship**: Disconnected (track absent and no alternate route exists).

## Cautions
- Assumes consistent button behavior across states.
- Requires accurate initial state observation.
- Does not account for unobserved interactions with non-inspection pair tracks.

Current observations and environment feedback always override this skill.