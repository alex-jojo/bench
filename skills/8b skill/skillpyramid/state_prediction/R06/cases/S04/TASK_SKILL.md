# Track Map Prediction for K2 (CD)

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict the track map after pressing K2 by analyzing the pre-press relationship of inspection pair CD and applying the button's toggle effect on the CD track.

## Possible Strategies
1. Verify CD track presence in current map
2. Determine K2's edit operation (add/remove) based on inspection pair
3. Simulate track change while preserving other tracks
4. Classify pre-press CD relationship (direct/indirect/disconnected)

## Retrieved Lessons
- **K2 (CD) always toggles the CD track** (confirmed by multiple skills)
- **Pre-press relationship classification** uses track-presence-connectivity-check to determine direct/indirect/disconnected states
- **Current tracks include CD** (AB, AC, AD, BD, BE, CD, DE)

## Execution Checklist
- **Verify CD presence**: Confirm CD exists in current tracks
- **Classify pre-press relationship**: 
  - Direct (CD track present)
  - Indirect (connected via AC/AD)
  - Disconnected (no path)
- **Apply K2 edit**: Remove CD track (since it's present)
- **Simulate new map**: Tracks become AB, AC, AD, BD, BE, DE
- **Post-press classification**: CD becomes indirect via A

## Cautions
- Assumes consistent toggle behavior for K2
- Requires verifying current track state before applying change
- Does not account for indirect effects beyond inspection pair toggle

Current observations and environment feedback always override this skill.