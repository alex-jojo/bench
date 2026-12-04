# Track Toggle Inspection Pair

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict the complete track map after pressing a button (K1, K2, or K3) that toggles the track between its assigned inspection pair (AB, CD, or BE) based on the pre-press relationship state.

## Possible Strategies
1. Evaluate the pre-press relationship between the inspection pair stations (direct/indirect/disconnected)
2. Toggle the track between the inspection pair:
   - Remove the track if it exists (direct connection)
   - Add the track if it does not exist (indirect or disconnected)
3. Maintain all other tracks unchanged

## Retrieved Lessons
- The core toggle logic is to remove an existing track or add a missing one between the inspection pair stations (track-toggle-inspection-pair)
- For K2 (CD), secondary modifications only apply if CD was disconnected before the press (state-prediction-r04-h03)
- Observed inconsistencies suggest verifying the inspection pair's direct connection status before toggling (state-prediction-r04-h07)

## Execution Checklist
1. Confirm the current track map state: AB, AC, AD, BD, BE, CD, DE
2. Identify the inspection pair for K2: CD
3. Check if CD exists in the current tracks (it does)
4. Remove CD from the track list
5. Verify no other tracks are modified (no secondary actions apply here)
6. Final track map: AB, AC, AD, BD, BE, DE

## Cautions
- Same button may have different effects based on initial track configuration
- Always verify the inspection pair's direct connection status before toggling
- Do not assume secondary modifications unless explicitly triggered by the pre-press relationship

Current observations and environment feedback always override this skill.