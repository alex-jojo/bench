# Predict Track Map After Pressing K3

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict the track map after pressing K3 (inspection pair BE) based on the pre-press relationship of BE and apply the corresponding track edit.

## Possible Strategies
1. Determine the pre-press relationship of BE (direct/indirect/disconnected).
2. Apply the edit for K3 based on the relationship: 
   - If direct, remove BE.
   - If indirect, add a track connecting BE indirectly.
   - If disconnected, add a track connecting BE.
3. Update the track map with the applied edit.

## Retrieved Lessons
- **K3 (BE)**: When the relationship is **direct**, remove the track between BE. When **indirect**, add a track that connects BE indirectly (e.g., BD). When **disconnected**, add a track that connects BE.
- **Current tracks**: AB, AC, AE, BC, BD, BE, CD. BE is present, so the pre-press relationship is **direct**.

## Execution Checklist
1. **Determine pre-press relationship of BE**:
   - BE is directly connected (track BE exists).
   - Relationship: **direct**.

2. **Apply K3 edit**:
   - Since BE is direct, **remove BE** from the track map.

3. **Update track map**:
   - Remove BE from the current tracks.
   - Resulting tracks: AB, AC, AE, BC, BD, CD.

## Cautions
- Ensure the edit follows the pre-press relationship rules strictly.
- Verify that the track edit aligns with the button's defined behavior (remove BE for direct relationship).
- Current observations always override the skill's predictions.

Current observations and environment feedback always override this skill.