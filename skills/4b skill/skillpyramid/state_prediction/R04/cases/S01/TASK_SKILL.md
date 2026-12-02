# Predict Track Map After K2 Press

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict the track map after pressing K2 and classify the station pair CD before the action.

## Possible Strategies
1. **Check CD's Current State**: Determine if CD is present in the current track map.
2. **Apply K2 Press**: Toggle the presence of CD based on its current state.
3. **Classify CD's Relationship**: Assess whether CD is directly connected, indirectly connected, or disconnected before the action.

## Retrieved Lessons
- **Toggle Rule (state-prediction-r04-h19)**: Pressing K2 toggles the track between C and D. If CD is present, it is removed; if absent, it is added.
- **State-Dependent Effects (state-prediction-r04-h03)**: Button actions may vary based on the current track state, requiring verification of CD's presence before toggling.
- **Track Classification (state-prediction-r04-h11)**: Direct connection exists if CD is present; indirect if connected via other stations; disconnected if no route exists.

## Execution Checklist
1. **Check CD's Presence**: CD is currently present in the track map (initial observation includes "CD").
2. **Apply K2 Press**: Toggle CD. Since CD is present, it will be removed from the track map.
3. **Classify CD Before Action**: CD is directly connected (direct) because a track exists between C and D.

## Cautions
- **State-Dependent Effects**: Button actions may have inconsistent outcomes based on the current track state. Verify CD's presence before applying the toggle.
- **Track Removal/ Addition**: Ensure that toggling CD correctly removes it from the map, as other tracks (e.g., CE) may influence the final state.
- **Classification Accuracy**: Confirm that CD's classification as "direct" is correct based on the current track configuration.

Current observations and environment feedback always override this skill.