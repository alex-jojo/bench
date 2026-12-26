# Track State Prediction After Button Press

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict the track configuration and connectivity classification of a station pair after a single button press, using inspection pair toggling logic and pre-press connectivity analysis.

## Possible Strategies
1. Confirm the current state of the inspection pair track (BE) from `current_tracks`
2. Apply the button press to toggle the track's presence (remove BE if present)
3. Classify the connectivity state of the pair before the toggle using BFS/DFS analysis
4. Predict the complete track map after the toggle operation

## Retrieved Lessons
- **Track Toggle Logic**: The button press toggles the presence of the inspection pair track (add if absent, remove if present). This is implemented through the `track-toggle-and-connectivity-classification` skill.
- **Connectivity Classification**: Before the toggle, the pair is classified as:
  - **Direct**: If the track exists between the pair
  - **Indirect**: If no direct track exists but a path exists through other tracks
  - **Disconnected**: If no path exists between the stations
- **State Preservation**: All tracks not in the inspection pair remain unchanged during the toggle operation

## Execution Checklist
1. **Verify Initial State**: Confirm `current_tracks` contains BE (it does)
2. **Apply Toggle**: Remove BE from tracks (K3 press effect)
3. **Classify Pre-Press Connectivity**:
   - BE track exists → **direct** classification
   - No need for BFS/DFS since direct track exists
4. **Predict Post-Press Tracks**: 
   - Remove BE from current tracks: [AB, AC, AE, BC, BD, CD]
   - All other tracks remain unchanged

## Cautions
- Assumes the inspection pair behavior is consistent across states
- Requires accurate initial track state observation
- Connectivity classification depends solely on the map state **before** the toggle
- Does not account for indirect route interactions beyond the inspection pair

Current observations and environment feedback always override this skill.