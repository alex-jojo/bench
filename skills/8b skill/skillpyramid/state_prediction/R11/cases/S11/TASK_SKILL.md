# Track Map Prediction for K1 Press

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict the complete track map after pressing K1 by analyzing the pre-press relationship of inspection pair AB and applying the button's track edit rule.

## Possible Strategies
1. Classify the pre-press relationship of AB as direct/indirect/disconnected using the current track configuration.
2. Apply the button's edit rule based on the relationship classification.
3. Update the track map by adding/removing the specified track.

## Retrieved Lessons
- **state-prediction-r11-h05**: For K1 (AB), if the relationship is direct, remove AB; if disconnected, add AE; if indirect, add BE.
- **state-prediction-r11-h13**: For K1 (AB), if the relationship is indirect, remove a track in the indirect path (e.g., CE).
- **state-prediction-r11-h16**: Pressing K1 toggles the AB track, but this conflicts with other rules.

## Execution Checklist
1. **Classify Relationship**: 
   - Current tracks: AC, AD, BC, BD, CD, CE, DE.
   - AB is not directly connected.
   - A and B are connected through C/D (indirect path).
   - **Relationship Classification**: indirect.

2. **Apply Button Rule**: 
   - For K1 (AB) with indirect relationship, add BE (from state-prediction-r11-h05) or remove CE (from state-prediction-r11-h13).
   - **Selected Action**: Add BE based on state-prediction-r11-h05's rule for indirect relationships.

3. **Update Track Map**: 
   - **Added Track**: BE.
   - **Final Tracks**: AC, AD, BC, BD, CD, CE, DE, BE.

## Cautions
- Assumes the rule from state-prediction-r11-h05 applies despite conflicting information in other skills.
- The edit target (BE) is chosen based on the most direct rule matching the indirect relationship classification.
- Verify the relationship classification aligns with the current map state before applying the edit.