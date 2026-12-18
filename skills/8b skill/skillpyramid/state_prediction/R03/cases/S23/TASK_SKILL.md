# Track Map Prediction for K1 Press

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict the track map state after pressing K1, including the classification of the AB inspection pair's pre-press relationship.

## Possible Strategies
1. **Pre-Press Inspection**: Classify the AB relationship using track presence analysis.
2. **Apply Button Effect**: Toggle the track associated with K1 (BE) based on the inspection pair's relationship.
3. **Post-Press Analysis**: Update the track map by removing/adding the target track and re-evaluate connectivity.

## Retrieved Lessons
- **state-prediction-r03-h11**: K1 toggles BE, removing it if present.
- **state-prediction-r03-h09**: K1 adds AC when disconnected but removes BE when present.
- **state-prediction-r03-h03**: K1 removes BE when pressed, breaking indirect connections.

## Execution Checklist
- **Pre-Press Check**: Confirm AB is present (direct connection). 
- **Button Effect**: Remove BE from the track map.
- **Post-Press Map**: Update tracks to exclude BE.

## Cautions
- Assumes K1's effect is to remove BE, not AB, despite the inspection pair being AB.
- Requires accurate initial track state verification to ensure BE is present before removal.
- No indirect track modifications beyond BE are accounted for.

Current observations and environment feedback always override this skill.