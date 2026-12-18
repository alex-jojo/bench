# Track Map Prediction After K2 Press

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict the complete track map after pressing K2 by analyzing the pre-press relationship of inspection pair CD and applying the button's toggle effect on the CD track.

## Possible Strategies
1. Confirm the pre-press relationship of inspection pair CD using track presence and connectivity checks
2. Apply K2's toggle effect on the CD track
3. Calculate the new track map after applying the edit

## Retrieved Lessons
- **K2 (CD) toggle rule**: Pressing K2 always toggles the CD track (adds if absent, removes if present)
- **Pre-press relationship classification**: Use track-presence-connectivity-check to determine if CD is direct (track exists), indirect (connected via other tracks), or disconnected (no route)
- **Track modification**: Only the CD track is modified; all other tracks remain unchanged

## Execution Checklist
1. **Verify current tracks**: Confirm CD is present in the initial state (`before`: ["AB", "AC", "AD", "AE", "BD", "CD", "CE"])
2. **Classify pre-press relationship**: 
   - CD track is present → direct relationship
3. **Apply K2 edit**: 
   - Since CD is present, pressing K2 removes it
4. **Calculate new track map**: 
   - Remove CD from the initial tracks
   - Final tracks: ["AB", "AC", "AD", "AE", "BD", "CE"]

## Cautions
- Assumes K2's edit always toggles the CD track as defined by the inspection pair
- No other tracks are modified beyond the CD track
- Confirms the pre-press relationship is direct due to the presence of the CD track

Current observations and environment feedback always override this skill.