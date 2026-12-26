# Track State Prediction for K3 Toggle

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict the complete track map after pressing K3 (which toggles the BE pair) based on the current track configuration.

## Possible Strategies
1. Identify K3's inspection pair (BE)
2. Check if BE exists in the current track list
3. Toggle BE's presence (remove if present, add if absent)
4. Maintain all other tracks unchanged

## Retrieved Lessons
- The track-toggle-inspection-pair skill confirms that pressing a button toggles the track between its assigned inspection pair stations (BE for K3)
- State-prediction-r11-h11 shows K3 removes BE when present (as seen in step 4)
- State-prediction-r11-h17 validates that K3 strictly affects only its assigned pair (BE) through the shared toggle mechanism

## Execution Checklist
1. Confirm current tracks: AB, AE, BC, BD, BE, CE, DE
2. Identify K3's inspection pair: BE
3. Check BE presence: BE is present in current tracks
4. Toggle BE: Remove BE from track list
5. Maintain all other tracks: AB, AE, BC, BD, CE, DE remain unchanged

## Cautions
- Ensure only BE track is toggled; verify no other tracks are modified
- Confirm toggle logic (add/remove) based on current state
- Validate that track presence/absence is accurately reflected in final map

Current observations and environment feedback always override this skill.