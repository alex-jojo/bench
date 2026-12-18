# Track Map Prediction for K1 Button Press

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict the track map after pressing K1 by analyzing the pre-press relationship of inspection pair AB and applying the button's defined edit.

## Possible Strategies
1. Confirm AB track presence in current map (direct connection)
2. Determine K1's edit operation (removes BE track)
3. Calculate new track configuration after BE removal
4. Classify AB's relationship type before press (direct)

## Retrieved Lessons
- **state-prediction-r03-h11**: K1 toggles BE track presence
- **state-prediction-r03-h09**: Pre-press relationship classification via track presence
- **state-prediction-r03-h06**: Inspection pair relationship determines edit target

## Execution Checklist
1. **Verify Initial State**: Confirm AB track exists (direct connection)
2. **Apply K1 Edit**: Remove BE track (present in initial state)
3. **Update Track Map**: Remove BE from current tracks
4. **Classify Relationship**: AB remains direct (track AB still present)

## Cautions
- Assumes consistent button behavior (K1 always toggles BE)
- Requires accurate initial track state verification
- No indirect track modifications beyond defined button rules

Current observations and environment feedback always override this skill.