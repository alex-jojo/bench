# Track State Prediction for K1 Button Press

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict the track map after pressing K1 by analyzing the pre-press relationship of the inspection pair AB and applying the button's fixed edit rule.

## Possible Strategies
1. **Classify Pre-Press Relationship**: Use track presence analysis to determine if AB is directly connected, indirectly connected, or disconnected.
2. **Apply Button Edit**: Based on the inspection pair AB and the button K1, toggle the presence of the track AB.
3. **Generate Post-Press Map**: Remove AB from the current tracks and list the updated track configuration.

## Retrieved Lessons
- **state-prediction-r03-h11**: Confirms K1 toggles the track between A and B. If AB is present, pressing K1 removes it.
- **state-prediction-r03-h09**: Emphasizes that button edits depend on the inspection pair's relationship, not the track's name.
- **state-prediction-r03-h05**: Validates that pre-press classification using track-presence-check is critical for accurate edits.

## Execution Checklist
- **Pre-Press Check**: Confirm AB is present in the current tracks (AB, AC, AD, AE, BC, BD, BE, CE).
- **Relationship Classification**: AB is directly connected (direct relationship).
- **Button Edit**: Press K1 to remove AB.
- **Post-Press Map**: Remove AB from the track list.

## Cautions
- Assumes K1's edit is to toggle AB, not other tracks like BE (as seen in other trajectories).
- Requires confirmation that the current map state includes AB before applying the edit.
- No indirect track modifications beyond the explicitly toggled track (AB).

Current observations and environment feedback always override this skill.