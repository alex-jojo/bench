# Track Map Prediction After K2 Press

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict the track map after pressing K2 by analyzing the pre-press relationship of the inspection pair CD and applying the button's toggle effect.

## Possible Strategies
1. Verify the presence of the CD track in the current map
2. Classify the relationship between C and D (direct/indirect/disconnected)
3. Apply K2's toggle effect to the CD track
4. Predict the resulting track configuration

## Retrieved Lessons
- **state-prediction-r03-h06**: K2 toggles the CD track directly based on its inspection pair
- **state-prediction-r03-h09**: Direct tracks are classified as "direct" when a physical connection exists
- **state-prediction-r03-h16**: Button actions follow fixed rules tied to their inspection pairs

## Execution Checklist
1. **Verify CD Presence**: Confirm CD is in the current tracks (it is)
2. **Classify Relationship**: 
   - CD track exists → **direct** relationship
3. **Apply K2 Effect**: 
   - K2 toggles CD → remove CD from the map
4. **Predict New Map**: 
   - Remove CD from the current tracks
   - Final tracks: AB, AC, AD, BD, BE, DE

## Cautions
- Assumes K2 strictly toggles CD per inspection pair rules
- No indirect track modifications beyond the explicitly toggled track
- Current observation overrides all assumptions

Current observations and environment feedback always override this skill.