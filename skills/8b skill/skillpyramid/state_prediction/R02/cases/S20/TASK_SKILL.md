# Predict Track Map After K2 Press

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict the track map configuration after pressing K2, focusing on the inspection pair CD and its pre-press relationship classification.

## Possible Strategies
1. **Analyze Pre-Press State**: Check if the CD track exists in the current map.
2. **Determine Relationship**: Classify CD's relationship as direct (track exists), indirect (track absent but alternate route exists), or disconnected (track absent and no alternate route).
3. **Apply Button Effect**: Toggle the CD track based on its current presence.
4. **Update Track Map**: Remove CD if present or add it if absent, keeping all other tracks unchanged.

## Retrieved Lessons
- **button-toggle-inspection-track**: K2 toggles the CD track. Pre-press relationship determines the operation (add/remove).
- **state-prediction-r02-h06**: K2's inspection pair CD has a direct relationship in the initial state (CD is present).
- **state-prediction-r02-h16**: Button presses affect only the inspection pair track, with no indirect modifications to other tracks.

## Execution Checklist
1. **Verify Current Tracks**: Confirm CD is present in the initial state (`before` contains "CD").
2. **Classify Pre-Press Relationship**: 
   - CD exists → **Direct** relationship.
3. **Apply Toggle Operation**: 
   - Remove CD from the track map since it is present.
4. **Finalize Track Map**: 
   - All tracks remain unchanged except CD, which is removed.

## Cautions
- Assumes consistent button behavior: K2 always toggles CD.
- No indirect effects on other tracks (e.g., BC or DE) are considered.
- Pre-press relationship classification is critical for accurate prediction.

Current observations and environment feedback always override this skill.