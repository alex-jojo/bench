# Button Press Track Prediction

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predicts the track map after pressing a button by analyzing the pre-press relationship of the inspection pair and applying the button's toggle effect on the target track.

## Possible Strategies
1. Verify the current presence of the inspection pair's track (CD)
2. Classify the pre-press relationship using track connectivity checks
3. Apply the button's toggle effect on the target track
4. Predict the resulting track configuration and connectivity

## Retrieved Lessons
- **state-prediction-r06-h04**: Confirms K2 toggles CD track. If CD is present, pressing K2 removes it.
- **button-press-relationship-check**: Pre-press relationship is determined by track presence and connectivity.
- **state-prediction-r06-h20**: Button presses toggle the inspection pair's track, with relationship classification based on track presence.

## Execution Checklist
1. **Verify Track Presence**: Confirm CD is present in initial tracks (AB, AC, AD, BD, BE, CD, CE)
2. **Classify Relationship**: 
   - CD track is present → direct relationship
   - AC/AD tracks exist → indirect path exists but does not affect direct track classification
3. **Apply Button Effect**: 
   - K2 toggles CD track (remove CD as it is present)
4. **Predict Post-Press State**: 
   - Tracks after removal: AB, AC, AD, BD, BE, CE
   - C and D now connected via A (AC and AD) → indirect relationship

## Cautions
- Assumes button effects are consistent across states
- Requires accurate initial track state verification
- Does not account for contextual dependencies beyond the inspection pair's defined track

Current observations and environment feedback always override this skill.