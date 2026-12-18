# Track Map Prediction After K3 Press

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predicts the complete track map after pressing K3 (BE) by classifying the pre-press relationship between B and E and applying the button's toggle operation.

## Possible Strategies
1. Classify the pre-press relationship between B and E using the track-relationship-classifier.
2. Apply K3's toggle operation to the BE track based on the classification.
3. Predict the resulting track map after the modification.

## Retrieved Lessons
- **state-prediction-r11-h18**: Pre-press relationship classification for K3 (BE) determines whether BE is direct/indirect/disconnected.
- **state-prediction-r11-h05**: K3's action toggles the BE track, adding/removing it based on its absence/presence.
- **state-prediction-r11-h09**: Direct connection (BE track present) triggers removal of BE track when K3 is pressed.

## Execution Checklist
1. **Classify Relationship**: 
   - Current tracks include BE (direct connection).
   - No indirect path exists (B connected to A/C/D; E connected to C, but no shared connections to B).
2. **Apply K3 Action**: 
   - Since BE is present (direct), remove the BE track.
3. **Predict Resulting Map**: 
   - Remove BE from the current tracks.
   - Final tracks: AB, AD, AE, BC, BD, CD.

## Cautions
- Assumes undirected tracks (BE = EB).
- Only evaluates the current map state; does not account for future changes.
- If BE were absent, the classification would be disconnected, and the action would add BE.

Current observations and environment feedback always override this skill.