# Track Relationship Prediction After Toggle

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict the track relationship (direct, indirect, disconnected) between inspection pair stations after applying a button press that toggles the inspection pair's track.

## Possible Strategies
1. Identify the inspection pair based on the pressed button (K1→AB, K2→CD, K3→BE)
2. Check the current presence of the inspection pair's track in the map state
3. Apply the toggle operation to the inspection pair's track
4. Classify the resulting relationship based on updated map state

## Retrieved Lessons
- **toggle-inspection-pair-track**: Toggles the track between inspection pair stations
- **state-prediction-r07-h01**: Classifies pre-press relationships using toggle operation
- **state-prediction-r07-h14**: Classifies relationships after toggle operation

## Execution Checklist
1. **Verify inspection pair mapping**: Confirm K1 corresponds to AB
2. **Check current track presence**: 
   - For AB, check if track exists in current state (before toggle)
3. **Apply toggle operation**: 
   - Remove AB track since it exists in current state
4. **Classify relationship after toggle**:
   - Check connectivity between A and B with updated tracks (AC, AD, AE, BD)
   - A is connected to C/D/E; B is connected to D
   - A and B are connected via D → **indirect** relationship

## Cautions
- Ensure other tracks remain unchanged during toggle
- Verify inspection pair mapping matches button assignment
- Account for indirect connections when classifying relationships
- The pre-press relationship is determined before applying the toggle

Current observations and environment feedback always override this skill.