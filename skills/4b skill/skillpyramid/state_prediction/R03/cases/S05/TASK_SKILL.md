# Predict Track Map After Pressing K3

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict the track map after pressing K3, considering the pre-press relationship of the inspection pair BE and applying the corresponding edit.

## Possible Strategies
1. Analyze the current track map to determine the pre-press relationship (direct, indirect, disconnected) for BE.
2. Determine the edit (add/remove) based on the relationship.
3. Apply the edit to the track map and output the resulting tracks.

## Retrieved Lessons
- **state-prediction-r03-h13**: The inspection pair BE is **indirect** (no direct track, but stations are connected via other tracks). Pressing K3 adds the track BE if it's indirect.
- **state-prediction-r03-h04**: The same button and relationship always select the same edit. If the relationship is indirect, the edit is to add the track.
- **state-prediction-r03-h11**: The edit is determined by the inspection pair's relationship, not arbitrary tracks.

## Execution Checklist
1. **Check current tracks**: Initial tracks are AB, AC, AD, AE, BC, CE, DE. BE is not present.
2. **Determine relationship**: B and E are connected via A (indirect), so the relationship is **indirect**.
3. **Apply edit**: Since the relationship is indirect, add the track BE.
4. **Output result**: Add BE to the initial tracks.

## Cautions
- Ensure the initial track map is correctly analyzed to avoid misclassifying the pre-press relationship.
- Verify that the edit aligns with the relationship classification.
- The same button and relationship always select the same edit, so consistency is crucial.