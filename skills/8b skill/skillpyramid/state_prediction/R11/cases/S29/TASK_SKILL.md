# Track Map Prediction for K1 Button Press

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predicts the track map after pressing K1 by analyzing the pre-press relationship of the inspection pair AB and applying the corresponding edit rule.

## Possible Strategies
1. Determine the pre-press relationship (direct/indirect/disconnected) between stations A and B using current tracks.
2. Apply the K1 button's edit rule based on the classified relationship.
3. Calculate the resulting track map after applying the edit.

## Retrieved Lessons
- **state-prediction-r11-h05**: Provides a rule table mapping K1's edit action to the pre-press relationship of AB. For indirect relationships, K1 adds BE.
- **state-prediction-r11-h16**: Indicates that K1 toggles the AB track, but this conflicts with the rule table in state-prediction-r11-h05.
- **state-prediction-r11-h07**: Emphasizes that button actions depend on pre-press relationship classification.

## Execution Checklist
1. **Classify Relationship**: 
   - Current tracks: AC, AD, BC, BD, DE.
   - AB is not directly connected. A is connected to C/D, B is connected to C/D. A and B are connected via C/D → **indirect**.
2. **Apply Button Rule**:
   - For K1 (AB), if relationship is **indirect**, add **BE** (per state-prediction-r11-h05 rule table).
3. **Update Track Map**:
   - Original tracks: AC, AD, BC, BD, DE.
   - Add BE → New tracks: AC, AD, BC, BD, DE, BE.

## Cautions
- The rule table in state-prediction-r11-h05 may conflict with other skills (e.g., state-prediction-r11-h16), but it is prioritized here due to its explicit mapping of relationship to edit.
- Ensure no other tracks are modified beyond the targeted edit.
- Verify that the relationship classification aligns with the current map state before applying the edit.

Current observations and environment feedback always override this skill.