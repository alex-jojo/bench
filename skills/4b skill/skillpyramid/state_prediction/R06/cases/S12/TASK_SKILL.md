# Predict Track Map After Pressing K2

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict the track map after pressing K2 (CD) by analyzing the pre-press relationship of the inspection pair and applying the consistent edit rule.

## Possible Strategies
1. **Identify Pre-Press Relationship**: Determine if stations C and D are directly connected, indirectly connected, or disconnected based on the initial track list.
2. **Apply Edit Rule**: Use the consistent edit rule for K2 (inspection pair CD) to either add or remove the track between C and D.
3. **Update Track Map**: Adjust the track map according to the edit and generate the final state.

## Retrieved Lessons
- **Direct Relationship**: If the inspection pair (CD) is present in the initial track list, their relationship is **direct**.
- **Consistent Edit Rule**: The same button (K2) and relationship always select the same edit. If the pair is **present**, the edit is to **remove** the track.
- **Track Map Update**: After applying the edit, remove the track from the initial list to form the final track map.

## Execution Checklist
- **Check Initial Tracks**: Confirm CD is present in the initial track list (before pressing K2).
- **Determine Relationship**: Since CD is present, the pre-press relationship is **direct**.
- **Apply Edit**: Press K2 to **remove** the track CD.
- **Generate Final Map**: Remove CD from the initial tracks to form the final track map.

## Cautions
- **Consistent Rule Application**: The edit for K2 is strictly based on the pre-press relationship. If the pair is present, the action is to remove it.
- **Track Presence Check**: Ensure CD is indeed present in the initial track list before applying the edit.
- **Environment Feedback**: Current observations and environment feedback always override this skill.

Current observations and environment feedback always override this skill.