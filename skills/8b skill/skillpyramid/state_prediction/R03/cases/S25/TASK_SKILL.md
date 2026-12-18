# Track State Prediction for K3 Button Press

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict the track map state after pressing K3 when initial tracks are empty, focusing on the BE inspection pair.

## Possible Strategies
1. Confirm initial track state of BE pair using track-presence-check
2. Apply K3's toggle operation to BE track
3. Predict resulting connectivity classification

## Retrieved Lessons
- K3 toggles BE track presence (state-prediction-r03-h13)
- Inspection pair relationships determine edit operations (state-prediction-r03-h16)
- Track presence checks classify relationships (state-prediction-r03-h18)

## Execution Checklist
1. **Pre-Press Check**: Verify BE track absence (initial state is empty)
2. **Edit Application**: Press K3 to add BE track (since it's absent)
3. **Post-Press Classification**: BE track exists → direct connection

## Cautions
- Assumes no pre-existing tracks (initial state is empty)
- Effects depend on initial track configuration
- No indirect connections exist with empty tracks

Current observations and environment feedback always override this skill.