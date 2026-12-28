# Predict Track Map After Pressing K3

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict the track map after pressing K3, focusing on the pre-press relationship of the inspection pair BE and applying the corresponding edit.

## Possible Strategies
1. **Analyze Pre-Press Relationship**: Check if BE is directly connected (track exists), indirectly connected (path exists via other stations), or disconnected (no path exists).
2. **Apply Edit Based on Relationship**: 
   - If direct: Remove the BE track.
   - If indirect: Add the BE track.
   - If disconnected: Add the BE track.
3. **Generate Post-Press Map**: Update the track map with the applied edit.

## Retrieved Lessons
- **Direct Relationship**: When BE is directly connected (track exists), the edit is to remove BE. This aligns with the initial observation where BE is present.
- **Indirect/Disconnected Relationship**: When BE is not directly connected, the edit is to add BE. However, the initial observation confirms BE is present, so this case does not apply.
- **Consistency Check**: Prioritize the initial observation over conflicting rules. The presence of BE in the initial track map confirms the pre-press relationship is direct.

## Execution Checklist
1. **Check Initial Tracks**: Confirm BE is present in the initial track map.
2. **Determine Relationship**: Since BE is directly connected, the relationship is **direct**.
3. **Apply Edit**: Remove the BE track.
4. **Generate Final Map**: Exclude BE from the initial tracks.

## Cautions
- **Conflicting Skills**: Some skills suggest BE might be indirectly connected, but the initial observation confirms BE is present. Always prioritize the initial observation.
- **Environment Feedback**: Current observations override any conflicting rules or assumptions.
- **Action Consistency**: The same button and relationship always select the same edit. If BE is direct, remove it; if indirect, add it.

Current observations and environment feedback always override this skill.