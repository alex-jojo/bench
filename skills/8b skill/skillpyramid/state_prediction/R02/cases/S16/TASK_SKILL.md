# Track Map Prediction for K1 Button Press

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict the track map after pressing K1 and classify the pre-press relationship of the inspection pair AB.

## Possible Strategies
1. **Classify Pre-Press Relationship**: Check if AB track exists in current map
2. **Apply Toggle Operation**: Remove AB track since it exists
3. **Predict Post-Press Map**: Maintain all tracks except AB

## Retrieved Lessons
- **button-toggle-inspection-track**: K1 toggles AB track based on pre-press connectivity
- **state-prediction-r02-h07**: Pre-press relationship determined by track presence before press
- **state-prediction-r02-h16**: Button press affects only inspection pair track

## Execution Checklist
- **Verify Current Tracks**: Confirm AB is present in initial state
- **Classify Relationship**: AB is directly connected (track exists)
- **Apply Toggle**: Remove AB track
- **Final Map**: AD, AE, BC, BD, BE, CE remain

## Cautions
- Assumes consistent button behavior across states
- No indirect track modifications
- Requires accurate initial connectivity assessment

Current observations and environment feedback always override this skill.