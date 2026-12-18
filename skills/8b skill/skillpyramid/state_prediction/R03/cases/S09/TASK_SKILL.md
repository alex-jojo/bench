# Track Relationship Prediction Skill

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict the track map after pressing K3 by analyzing the pre-press relationship of the inspection pair BE and applying the button's toggle rule.

## Possible Strategies
1. **Classify Pre-Press Relationship**: Use track presence checks to determine if BE is directly connected, indirectly connected, or disconnected.
2. **Apply Button Rule**: Based on the inspection pair (BE) and button (K3), toggle the presence of the track between B and E.
3. **Predict Post-Press State**: Update the track map by adding/removing the track and reclassify connectivity.

## Retrieved Lessons
- **state-prediction-r03-h06**: K3 toggles the BE track. If absent, it is added.
- **state-prediction-r03-h09**: Pre-press relationship classification is critical for determining toggle logic.
- **state-prediction-r03-h03**: K3 adds DE when pressed, but this may depend on state-specific rules.

## Execution Checklist
1. **Check Current Tracks**: Confirm BE is not present in `before` ([AB, AD, BC, BD, CE, DE]).
2. **Classify Relationship**: 
   - BE is **indirect** (B-D-E path via BD and DE).
3. **Apply Button Effect**: 
   - Pressing K3 adds BE (since it is absent).
4. **Update Track Map**: 
   - New tracks: [AB, AD, BC, BD, CE, DE, BE].

## Cautions
- Assumes K3 toggles BE directly. Conflicting rules (e.g., adding DE) may exist in other contexts but are not applicable here.
- Verify the inspection pair's relationship classification matches the current track state.
- No other tracks are modified beyond the inspection pair's rule.