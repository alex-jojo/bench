# Track State Prediction for K2 Button Press

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict the track map after pressing K2 and classify the pre-press relationship of the inspection pair CD.

## Possible Strategies
1. Verify CD track presence in current state
2. Determine K2's edit direction (add/remove)
3. Calculate post-press track configuration
4. Classify pre-press relationship type

## Retrieved Lessons
- **K2 (CD)** toggles the presence of the **CD** track based on current state (state-prediction-r03-h06)
- Pre-press relationship classification uses track presence analysis (state-prediction-r03-h05)
- Button press effects depend on current map state (state-prediction-r03-h11)

## Execution Checklist
1. **Verify CD Track Presence**: Confirm CD is present in current tracks [AB, AC, AD, BD, BE, CD, CE]
2. **Determine Edit Direction**: Since CD is present, pressing K2 will **remove** CD
3. **Calculate Post-Press Tracks**: Remove CD from current tracks
   - New tracks: [AB, AC, AD, BD, BE, CE]
4. **Classify Pre-Press Relationship**: 
   - CD has a direct track (CD exists)
   - Classification: **direct**

## Cautions
- Assumes consistent button behavior based on current state
- Requires accurate initial track state verification
- No indirect track modifications beyond defined button rules

Current observations and environment feedback always override this skill.