# Button Press Track Prediction Skill

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict the track map state after pressing a button by analyzing pre-press relationships and applying the button's toggle effect to the inspection pair track.

## Possible Strategies
1. Confirm the pre-press existence of the inspection pair track (AB for K1)
2. Apply the toggle effect based on the current track state
3. Analyze resulting connectivity for the inspection pair stations

## Retrieved Lessons
- **button-toggle-inspection-track**: Toggles the inspection pair track based on presence/absence
- **state-prediction-r02-h11**: Pre-press relationships determine toggle behavior
- **state-prediction-r02-h07**: Same button always toggles the same track

## Execution Checklist
1. **Identify Inspection Pair**: K1 corresponds to AB
2. **Check Track Presence**: AB is present in current tracks [AB, AC, AD, AE, BD]
3. **Determine Pre-Press Relationship**: 
   - Direct (track exists)
4. **Apply Toggle Effect**: 
   - Remove AB track (present → absent)
5. **Update Track Map**: 
   - New tracks: AC, AD, AE, BD
6. **Classify Post-Press Relationship**: 
   - Indirect (no direct track, but A-D-B route exists)

## Cautions
- Ensure only the inspection pair track (AB) is modified
- Verify alternate routes exist for indirect connections
- No other tracks are affected by the button press

Current observations and environment feedback always override this skill.