# Track Map Prediction for K3 Button Press

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict the track map after pressing K3 by analyzing the pre-press relationship of the inspection pair BE and applying the corresponding edit.

## Possible Strategies
1. **Determine Pre-Press Relationship**: Check if BE is directly connected (direct), indirectly connected (indirect), or disconnected.
2. **Apply Edit Based on Relationship**: 
   - If **direct**, remove the track BE.
   - If **disconnected**, add the track BE.
3. **Update Track Map**: Modify the current track map according to the edit.

## Retrieved Lessons
- **K3 (BE) Relationship**: Based on the initial track map, BE is directly connected (present), so the relationship is **direct**.
- **Edit Rule**: When the relationship is **direct**, the action is to **remove** the track BE.
- **Track Map Update**: Remove BE from the current track list.

## Execution Checklist
1. **Check Current Tracks**: Confirm BE is present in the initial track list.
2. **Determine Relationship**: Since BE is directly connected, the relationship is **direct**.
3. **Apply Edit**: Remove BE from the track list.
4. **Verify Result**: Ensure the final track map reflects the removal of BE.

## Cautions
- Ensure the relationship is correctly determined based on the current track state.
- Verify the edit action aligns with the relationship (remove BE for direct, add BE for disconnected).
- Current observations and environment feedback always override this skill.