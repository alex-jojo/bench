# Track Map Prediction for K1 Press

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict the track map after pressing K1 by determining the pre-press relationship of the inspection pair AB and applying the button's edit rule.

## Possible Strategies
1. Confirm the pre-press relationship between A and B
2. Apply K1's edit rule (toggle AB track presence)
3. Generate the updated track map excluding AB

## Retrieved Lessons
- **K1 (AB) Edit Rule**: Pressing K1 toggles the AB track (state-prediction-r09-h17). If AB is present (direct), it is removed; if absent, it is added.
- **Relationship Classification**: Direct if stations are connected by a track (state-prediction-r09-h08).
- **Track Preservation**: All tracks except the target track are maintained (state-prediction-r09-h05).

## Execution Checklist
1. **Confirm Current Tracks**: AB, AC, AD, AE, BC, BD, CD are present
2. **Determine Pre-Press Relationship**: 
   - AB exists directly (direct relationship)
3. **Apply Edit Rule**: 
   - Pressing K1 removes AB (direct → disconnected)
4. **Generate Updated Map**: 
   - Remove AB from the track list
   - Maintain all other tracks: AC, AD, AE, BC, BD, CD

## Cautions
- Assumes K1's primary effect is toggling AB (not other tracks)
- Verifies indirect connectivity remains intact after AB removal
- Accounts for potential edge cases where other tracks might be affected (per state-prediction-r09-h08)

Current observations and environment feedback always override this skill.