# Track Map Prediction for K2 Button Press

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict the track map after pressing K2 and classify the CD pair's relationship before the toggle.

## Possible Strategies
1. **Confirm Current State**: Verify CD track exists in the initial tracks list
2. **Classify Relationship**: Use track-relationship-classifier to determine CD's state (direct/indirect/disconnected)
3. **Apply Toggle Logic**: Remove CD track since it's present
4. **Predict New Map**: Exclude CD while retaining all other tracks

## Retrieved Lessons
- **state-prediction-r04-h11** confirms K2 (CD) should be classified as indirect in some states but direct here due to existing track
- **button-toggle-with-classifier** ensures toggling only affects the specified track (CD)
- **track-relationship-classifier** determines CD's state as direct before the press

## Execution Checklist
- **Verify Current Tracks**: Confirm CD is present in ["AB", "AC", "AD", "BD", "BE", "CD", "DE"]
- **Classify CD Relationship**: Direct (track exists)
- **Apply K2 Toggle**: Remove CD track
- **Predict New Tracks**: ["AB", "AC", "AD", "BD", "BE", "DE"]

## Cautions
- Ensure only CD track is modified
- Maintain other tracks (AB, AC, AD, BD, BE, DE) unchanged
- Verify classification is based solely on pre-toggling state
- Confirm indirect paths (like C-A-D) don't affect classification before the press

Current observations and environment feedback always override this skill.