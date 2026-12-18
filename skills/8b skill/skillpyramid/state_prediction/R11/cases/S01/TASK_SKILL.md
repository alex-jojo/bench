# Track Map Prediction for K2 Button Press

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict the track map after pressing K2 by analyzing the pre-press relationship of inspection pair CD and applying the button's effect.

## Possible Strategies
1. Classify the pre-press relationship of CD using track-relationship-classifier
2. Apply K2's button effect based on the classification
3. Predict the resulting track map state

## Retrieved Lessons
- From state-prediction-r11-h05: K2 (CD) removes the CD track when the relationship is direct
- From state-prediction-r11-h16: Button presses toggle the track between their inspection pair stations
- From state-prediction-r11-h14: Track toggling depends on pre-press relationship classification

## Execution Checklist
1. **Classify Relationship**: Check current tracks for CD connection
   - Current tracks include CD (explicit track present)
   - Relationship classification: **direct** (direct track exists)

2. **Apply Button Effect**: 
   - For K2 (CD) with direct relationship: **remove CD** track

3. **Predict Resulting Tracks**:
   - Remove CD from current tracks: 
     - Before: [AB, AC, AD, AE, BD, CD, CE]
     - After: [AB, AC, AD, AE, BD, CE]

## Cautions
- Assumes consistent button behavior as per problem statement
- Only modifies the targeted track (CD) as per rules
- Validated against rule tables in retrieved skills

Current observations and environment feedback always override this skill.