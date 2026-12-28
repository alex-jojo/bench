# Predict Track Map After Pressing K3

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict the track map after pressing K3, considering the pre-press relationship of BE and applying the consistent edit for K3.

## Possible Strategies
1. Analyze the pre-press relationship of BE (direct, indirect, or disconnected) based on the current tracks.
2. Apply the consistent edit for K3 (add or remove a track) based on the retrieved skill patterns.
3. Generate the post-press track map by modifying the current tracks accordingly.

## Retrieved Lessons
- **K3 (BE) Edit Pattern**: When BE is present (direct relationship), the edit is to remove BE. When BE is absent (disconnected or indirect), the edit is to add BE or a track connected to E.
- **Pre-Press Relationship**: BE is present in the current tracks, indicating a direct relationship.
- **Consistent Edit**: The same button and relationship (K3: BE) always select the same edit (remove BE when present).

## Execution Checklist
1. **Check Current Tracks**: Confirm BE is present in the before state.
2. **Determine Relationship**: Since BE is present, the relationship is direct.
3. **Apply Edit**: Remove BE as per the consistent rule for K3.
4. **Generate After State**: Remove BE from the current tracks.

## Cautions
- Ensure the edit aligns with the retrieved skill's consistent pattern (remove BE when present).
- Verify the pre-press relationship based on the provided tracks.
- The final track map after pressing K3 will exclude BE.