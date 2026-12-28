# Predict Track Map After Pressing K2

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict the track map after pressing K2, considering the pre-press relationship of the inspection pair CD and applying the corresponding edit.

## Possible Strategies
1. Analyze the current track map to determine the pre-press relationship of CD (direct, indirect, or disconnected).
2. Apply the edit for K2 based on the relationship (add or remove a track).

## Retrieved Lessons
- **K2 (CD)**: When the relationship is **disconnected**, the edit is to **add CD**. When the relationship is **connected** (direct or indirect), the edit is to **remove CD**.
- **Relationship classification**: CD is **indirect** (connected via B) but **not disconnected** (no direct track, but a path exists).

## Execution Checklist
1. **Check current tracks**: CD is not present (no direct track).
2. **Determine relationship**: CD is **indirect** (connected via B).
3. **Apply edit**: Remove CD (since relationship is connected). However, CD is not present, so the action has no effect.
4. **Final track map**: Tracks remain unchanged (AC, AE, BC, BD, BE, CE, DE).

## Cautions
- Ensure the relationship is correctly classified based on current tracks.
- If CD is not present, the edit for K2 has no effect.
- The same button and relationship always select the same edit, but the effect depends on the track's presence.