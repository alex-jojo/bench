# Track Map Prediction for K2 Press

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predicts the track map after pressing K2 by evaluating the pre-press relationship of the inspection pair CD and applying the corresponding edit rule.

## Possible Strategies
1. Classify the pre-press relationship of CD (direct/indirect/disconnected)
2. Apply K2's edit rule based on the classification
3. Generate the updated track configuration

## Retrieved Lessons
- **state-prediction-r11-h04**: For K2 (CD), if the relationship is direct, no change is made to the track.
- **state-prediction-r11-h16**: Pressing K2 toggles the CD track, removing it if present.
- **state-prediction-r11-h05**: The pre-press relationship for CD is direct since the track exists.

## Execution Checklist
1. **Classify Relationship**: CD is present in current tracks → direct relationship.
2. **Apply Edit Rule**: 
   - According to state-prediction-r11-h04, direct relationship → do nothing.
   - According to state-prediction-r11-h16, toggle CD → remove it.
3. **Generate Updated Map**: 
   - If do nothing: Tracks remain [AB, AC, AD, BD, BE, CD, CE]
   - If toggle: Tracks become [AB, AC, AD, BD, BE, CE]

## Cautions
- Assumes consistent button behavior as per problem rules.
- Requires accurate pre-press relationship classification.
- Conflicting rules between state-prediction-r11-h04 and state-prediction-r11-h16 may require further validation.

Current observations and environment feedback always override this skill.