# Track Map Prediction for K2 Button Press

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict the track map after pressing K2 by determining the pre-press relationship of the inspection pair CD and applying the button's track edit rule.

## Possible Strategies
1. **Identify Inspection Pair**: K2 corresponds to the station pair CD.
2. **Determine Pre-Press Relationship**:
   - Check for direct track (CD) in current tracks.
   - If absent, check for indirect connection via other stations.
3. **Apply Button Rule**: Based on the relationship, apply the rule for K2 (toggles CD track).
4. **Predict Post-Press Tracks**: Add/remove CD track and list all tracks.

## Retrieved Lessons
- **K2 Toggle Rule**: Pressing K2 toggles the CD track (state-prediction-r12-h12).
- **Relationship Classification**: Indirect connection exists if stations are linked via other tracks (state-prediction-r12-h20).
- **Track Verification**: Current tracks include BC and BD, creating an indirect path between C and D (state-prediction-r12-h07).

## Execution Checklist
1. **Verify Current Tracks**: Confirm CD is absent from ["AC", "AE", "BC", "BD", "BE", "CE", "DE"].
2. **Check Indirect Connection**: 
   - Station C is connected to B (BC).
   - Station D is connected to B (BD).
   - This creates an indirect path C-B-D.
3. **Apply K2 Rule**: Since CD is absent, pressing K2 adds CD.
4. **List Post-Press Tracks**: Include all original tracks plus the new CD track.

## Cautions
- Assumes consistent button behavior (K2 toggles CD).
- Requires accurate initial track state verification.
- No evidence of secondary effects beyond CD toggle.

Current observations and environment feedback always override this skill.