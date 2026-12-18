# Button Press Track Prediction Skill

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict the track map state after pressing a button, focusing on the inspection pair's relationship and track toggle effects.

## Possible Strategies
1. **Pre-Press Relationship Check**: Use track-presence-connectivity-check to determine if the inspection pair (AB for K1) has a direct track, indirect route, or is disconnected.
2. **Button Effect Application**: Apply the toggle rule for K1 (AB) - add the track if absent, remove if present.
3. **State Update**: Combine the original tracks with the toggle result to form the new map.

## Retrieved Lessons
- **Track Toggle Rule**: K1 toggles the AB track (state-prediction-r06-h20).
- **Relationship Classification**: Indirect routes via shared connections (state-prediction-r06-h07).
- **Consistent Editing**: Only the inspection pair's track is modified (state-prediction-r06-h14).

## Execution Checklist
1. **Verify Initial Tracks**: Confirm current tracks are AC, AD, BC, BD, DE.
2. **Classify AB Relationship**: 
   - A connected to C/D, B connected to C/D → indirect route exists.
   - No direct AB track → relationship is **indirect**.
3. **Apply K1 Edit**: 
   - AB track is absent → **add AB**.
4. **Update Track Map**: 
   - New tracks: AC, AD, BC, BD, DE, AB.
   - Final state includes all original tracks plus AB.

## Cautions
- Assumes consistent toggle behavior for K1 (no rule exceptions).
- Requires accurate initial track state verification.
- Does not account for indirect effects beyond the inspection pair's toggle.

Current observations and environment feedback always override this skill.