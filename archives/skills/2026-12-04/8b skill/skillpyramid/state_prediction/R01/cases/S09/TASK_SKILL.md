# Track State Prediction for K3 Press

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict the track configuration after pressing K3 and classify the BE pair's relationship before the press.

## Possible Strategies
1. **Classify Pre-Press Relationship**: Determine if BE is directly connected, indirectly connected, or disconnected using current tracks.
2. **Apply K3 Toggle**: Add the BE track since it is absent in the current state.
3. **Predict Post-Press Tracks**: Include the newly added BE track in the updated map.

## Retrieved Lessons
- **state-prediction-r01-h16**: Classifies relationships based on track presence and connectivity paths.
- **state-prediction-r01-h13**: Confirms K3 toggles the BE track.
- **state-prediction-r01-h04**: Ensures only the BE track is modified.

## Execution Checklist
1. **Check Current Tracks**: Confirm BE is absent (current tracks: AB, AD, BC, BD, CE, DE).
2. **Classify BE Relationship**: 
   - BE is not directly connected.
   - Path exists via BD and DE (B-D-E), so relationship is **indirect**.
3. **Apply K3 Toggle**: Add BE track.
4. **Update Track Map**: New tracks include BE.

## Cautions
- Ensure no other tracks are modified besides BE.
- Verify connectivity paths are correctly identified.
- Maintain other tracks (AB, AD, BC, BD, CE, DE) unchanged.

Current observations and environment feedback always override this skill.