# Track Map Prediction for K3 Button Press

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict the track map state after pressing K3 by analyzing the pre-press relationship of the BE inspection pair and applying the button's toggle effect.

## Possible Strategies
1. Confirm the pre-press relationship of BE pair (direct/indirect/disconnected)
2. Apply K3's toggle operation to the BE track
3. Generate updated track map with only the edited track changed

## Retrieved Lessons
- **K3 (BE)** toggles the BE track according to the pre-press relationship (state-prediction-r02-h07)
- The pre-press relationship determines the toggle action: 
  - Direct: Remove BE track
  - Indirect: Add DE track
  - Disconnected: Add BE track
- The same button always toggles its assigned track (button-toggle-inspection-track)

## Execution Checklist
1. **Verify Current Tracks**: Confirm BE is present in the initial state
2. **Classify Pre-Press Relationship**: 
   - BE track exists → Direct relationship
3. **Apply Toggle Operation**: 
   - Since BE is directly connected, pressing K3 removes the BE track
4. **Update Track Map**: 
   - Remove BE from the track list
   - Maintain all other tracks (AB, AD, AE, BC, BD, CD)

## Cautions
- Assumes consistent button behavior as described in retrieved skills
- Requires accurate initial track state verification
- No other tracks are affected by this operation

Current observations and environment feedback always override this skill.