# Track Map Prediction for K2 Button Press

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict the track map state after pressing K2, focusing on the CD inspection pair's pre-press relationship and toggle effect.

## Possible Strategies
1. **Pre-Press Analysis**: Use track presence and connectivity checks to classify CD's relationship.
2. **Apply Toggle Rule**: K2 toggles CD track (add if absent, remove if present).
3. **Post-Press Prediction**: Update track configuration and reclassify connectivity.

## Retrieved Lessons
- **K2 (CD) Toggle Logic**: Confirmed in state-prediction-r01-h03 and state-prediction-r01-h07 as a direct track toggle.
- **Connectivity Check**: Relies on track-presence-and-connectivity-checker to determine indirect connections via existing tracks.

## Execution Checklist
- **Current Tracks**: AC, AE, BC, BD, BE, CE, DE (CD is absent).
- **Pre-Press Relationship**: 
  - CD track is absent.
  - C is connected to B (BC) and D is connected to B (BD), creating an indirect path (C-B-D).
  - **Classification**: Indirect.
- **Apply K2 Edit**: 
  - Toggle CD track (add since it's absent).
  - New track configuration: AC, AE, BC, BD, BE, CE, DE, CD.
- **Post-Press Relationship**: 
  - CD track is now present.
  - **Classification**: Direct (direct track between C and D).

## Cautions
- Assumes no other tracks are modified beyond the K2 toggle.
- Requires accurate initial track configuration input.
- Connectivity depends on undirected track properties (AB = BA).

Current observations and environment feedback always override this skill.