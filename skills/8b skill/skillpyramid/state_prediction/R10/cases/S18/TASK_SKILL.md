# Track Prediction for K1 AB Relationship

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predicts the track map after pressing K1 by analyzing the pre-press relationship of inspection pair AB and applying the button's edit rule.

## Possible Strategies
1. Classify AB's pre-press relationship using current tracks
2. Apply K1's toggle effect based on classification
3. Predict resulting track configuration

## Retrieved Lessons
- **state-prediction-r10-h05**: K1 toggles AB track presence based on pre-press relationship
- **track-toggle-via-inspection-pairs**: Disconnected pairs get added, direct pairs get removed
- **track-toggle-r10-h04**: Pre-press relationship determines toggle action (add/remove)

## Execution Checklist
1. **Verify current tracks**: Confirm AB is present in initial state
2. **Classify relationship**: AB has direct connection (track exists)
3. **Apply K1 effect**: Remove AB track (since it's direct)
4. **Predict post-press**: Tracks become [AC, AD, AE, BC, BD, BE, DE]

## Cautions
- Assumes consistent button-action relationship
- Requires accurate initial relationship classification
- Does not account for indirect connections or dynamic changes beyond single button press

Current observations and environment feedback always override this skill.