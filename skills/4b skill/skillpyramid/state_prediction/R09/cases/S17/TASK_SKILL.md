# Toggle Track on Button Press

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict the track map after pressing a button (K1, K2, or K3) that toggles the presence of a specific track between two stations in the inspection pair.

## Possible Strategies
1. Identify the station pair for the pressed button (K1: AB, K2: CD, K3: BE).
2. Check if the track between the pair exists in the current map.
3. Toggle the track's presence (add if absent, remove if present).
4. Update the track map accordingly.

## Retrieved Lessons
- **Button Toggling**: Pressing a button (e.g., K1) toggles the presence of the track between its assigned pair (e.g., AB). This is supported by the trajectory analysis in `state-prediction-r09-h12` and `state-prediction-r09-h08`.
- **Track Classification**: Before pressing, classify the pair as direct (track exists), indirect (connected via other stations), or disconnected (no route). This is validated by `state-prediction-r09-h08`.
- **Consistent Effects**: The same button always toggles the same track, though some steps show conflicting behavior (e.g., K1 removing AE). This is noted in `state-prediction-r09-h08` and `state-prediction-r09-h10`.

## Execution Checklist
1. **Identify Pair**: Confirm the inspection pair for the pressed button (K1: AB, K2: CD, K3: BE).
2. **Check Current Track**: Verify if the track between the pair exists in the current map.
3. **Toggle Track**: 
   - If the track exists, remove it.
   - If the track is absent, add it.
4. **Update Map**: Remove or add the track and ensure no other tracks are modified unless explicitly stated by the button's effect.
5. **Classify Pair**: Before pressing, determine if the pair is direct, indirect, or disconnected based on the current map.

## Cautions
- **Consistency**: The same button always toggles the same track, but some steps show conflicting behavior (e.g., K1 removing AE). This may indicate an unresolved case where the button affects unrelated tracks.
- **State Dependency**: The button's effect may depend on the current track state. Ensure the toggle logic aligns with the button's assigned pair.
- **Unverified Effects**: Some button presses (e.g., K1) may remove tracks not directly tied to the pair, as seen in `state-prediction-r09-h08`. This requires further validation.

Current observations and environment feedback always override this skill.