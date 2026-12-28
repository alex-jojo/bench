# Predict Track Map After Pressing K3

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict the track map after pressing K3, focusing on the inspection pair BE and applying the consistent rule for K3.

## Possible Strategies
1. Analyze the pre-press relationship of BE (direct/indirect/disconnected) using current tracks.
2. Apply the edit for K3 based on the consistent rule: remove a track connected to the second station in the pair (E).
3. Generate the final track map after the edit.

## Retrieved Lessons
- **K3 (BE) Rule**: Removes a track connected to the second station (E). 
- **Pre-press Relationship**: BE is indirectly connected via D and C (tracks BD, CD, CE, AE, AD).
- **Track Analysis**: K3's edit targets tracks connected to E (e.g., CE).

## Execution Checklist
1. **Current Tracks**: AC, AD, AE, BD, CE, DE.
2. **Pre-press Relationship for BE**: Indirect (connected via D and C).
3. **Edit for K3**: Remove CE (track connected to E).
4. **Post-press Tracks**: AC, AD, AE, BD, DE.

## Cautions
- Ensure the edit aligns with the consistent rule for K3 (removing tracks connected to E).
- Verify the pre-press relationship based on current tracks, not just the inspection pair.
- The final track map must exclude CE after the edit.