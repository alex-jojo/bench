# Predict Track Map After Pressing K3

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict the track map after pressing K3 (BE) based on the pre-press relationship of the inspection pair.

## Possible Strategies
1. Analyze the current track configuration to determine the pre-press relationship of BE (direct/indirect/disconnected).
2. Apply the corresponding edit (add/remove track) based on the relationship.
3. Output the updated track map.

## Retrieved Lessons
- **Relationship Classification**: BE is indirectly connected via D (tracks BD and DE).
- **Button Action Logic**: For indirect relationships, pressing K3 removes a track in the path (e.g., DE).
- **Track Modification Rules**: Remove DE to disconnect BE's path while maintaining indirect connectivity.

## Execution Checklist
1. **Classify BE's relationship**: 
   - Direct: BE present (not the case).
   - Indirect: Connected via D (BD and DE).
   - Disconnected: No path (not the case).
2. **Apply edit**: Remove DE (track in the path between B and E).
3. **Update track map**: Remove DE from the current tracks.

## Cautions
- Ensure the relationship classification is accurate before applying the edit.
- Verify that the action aligns with the rule table for the inspection pair.
- Current observations and environment feedback always override this skill.