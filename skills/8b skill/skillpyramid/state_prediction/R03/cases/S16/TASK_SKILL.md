# Track Map Prediction for K1 Press

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict the track map after pressing K1 and classify the pre-press relationship of the inspection pair AB.

## Possible Strategies
1. **Classify Pre-Press Relationship**: Use track-presence-check to determine if AB is directly connected, indirectly connected, or disconnected.
2. **Apply Button Edit**: Based on the inspection pair (AB) and button (K1), toggle the track BE (as per rule K1 → BE).
3. **Update Track Map**: Remove BE from the current tracks and evaluate new connectivity.

## Retrieved Lessons
- **K1 (AB)** toggles **BE** (from state-prediction-r03-h03 and state-prediction-r03-h05). 
- **Direct/Indirect/Disconnected Classification** depends on track presence (from state-prediction-r03-h11 and state-prediction-r03-h05).
- **Button Effects** are fixed per button, regardless of inspection pair (from state-prediction-r03-h14).

## Execution Checklist
1. **Pre-Press Relationship Check**: 
   - AB is **direct** (track AB is present in initial tracks: AB, AD, AE, BC, BD, BE, CE).
2. **Apply K1 Edit**: 
   - Remove **BE** (since it is present in initial tracks).
3. **Post-Press Tracks**: 
   - Remaining tracks: AB, AD, AE, BC, BD, CE.
4. **Post-Press Connectivity**: 
   - AB remains direct. 
   - A and B are still directly connected via AB.

## Cautions
- Assumes the rule K1 → BE is valid despite conflicting skill descriptions. 
- Requires accurate initial track state verification (BE is present before pressing K1). 
- Does not account for indirect effects beyond the explicitly toggled track (BE).