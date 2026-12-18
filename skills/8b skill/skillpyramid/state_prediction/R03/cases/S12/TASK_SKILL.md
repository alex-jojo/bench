# Track Map Prediction for K2 Button Press

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict the track map state and relationship classification after pressing K2, using pre-press track presence analysis and button toggle rules.

## Possible Strategies
1. **Pre-Press Inspection**: Verify CD track presence in the current state.  
2. **Button Effect Application**: Toggle CD track (remove if present, add if absent).  
3. **Post-Press Connectivity Analysis**: Classify the relationship between C and D after the edit.  

## Retrieved Lessons
- **state-prediction-r03-h06**: K2 toggles CD track directly.  
- **state-prediction-r03-h09**: Pre-press relationship classification depends on track presence.  
- **state-prediction-r03-h05**: Direct track presence determines initial relationship.  

## Execution Checklist
- **Verify CD Track Presence**: Confirm CD exists in the current tracks.  
- **Apply K2 Toggle**: Remove CD from the track map.  
- **Classify Post-Edit Relationship**: Check if C and D are directly connected (no), indirectly connected (via A), or disconnected (no).  

## Cautions
- Assumes K2 only affects CD track.  
- Requires accurate initial track state verification.  
- Post-press indirect connectivity must be validated through remaining tracks (AC, AD, AE, etc.).  

Current observations and environment feedback always override this skill.