# Button Press Track Prediction for K3 (BE)

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predicts the track map after pressing K3 by analyzing the pre-press relationship between B and E and applying the button's edit rule.

## Possible Strategies
1. Classify the pre-press relationship between B and E using the current track state.
2. Apply K3's button-specific rule based on the relationship classification.
3. Update the track map by adding/removing the targeted track.

## Retrieved Lessons
- **state-prediction-r11-h18**: K3 adds BE if the relationship is indirect (no direct track but connected via other stations).
- **state-prediction-r11-h05**: K3's effect depends on the relationship classification, with indirect paths requiring BE addition.
- **state-prediction-r11-h13**: K3 removes indirect path tracks, but this conflicts with h18's direct BE addition. Prioritize h18's explicit BE toggle rule.

## Execution Checklist
1. **Verify current tracks**: AB, AC, AD, AE, BC, CE, DE (BE is absent).
2. **Check B-E connectivity**:
   - No direct BE track.
   - Indirect paths exist: B-A-E (via AB and AE) and B-C-E (via BC and CE).
3. **Classify relationship**: Indirect (connected through other tracks).
4. **Apply K3 rule**: Add BE track (since it's absent and relationship is indirect).
5. **Update track map**: Add BE to the existing tracks.

## Cautions
- Button effects may vary based on current track state; prioritize explicit rules over indirect path modifications.
- Ensure no other tracks are modified except the targeted BE track.
- Relationship classification must consider all existing indirect connections.

Current observations and environment feedback always override this skill.