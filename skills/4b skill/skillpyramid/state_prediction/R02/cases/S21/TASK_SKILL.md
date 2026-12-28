# Predict Track Map After K1 Press

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict the track map after pressing K1, focusing on the inspection pair AB. The edit depends on whether AB is directly connected before the press.

## Possible Strategies
1. **Check the pre-press relationship** of AB in the current track map.
2. **Apply the edit**:
   - If AB is **direct** (present), remove AB.
   - If AB is **disconnected** (absent), add AB.
3. **Output the updated track map** after the edit.

## Retrieved Lessons
- **K1 (AB)**: When the inspection pair is **direct**, the edit is to **remove AB** (state-prediction-r02-h15, state-prediction-r02-h20).
- **Track modification rules**: Edits target only the inspection pair's track, not unrelated tracks (state-prediction-r02-h13, state-prediction-r02-h14).
- **Consistency**: The same button and relationship always select the same edit (state-prediction-r02-h15, state-prediction-r02-h13).

## Execution Checklist
1. **Check current tracks**: Confirm AB is present (direct) or absent (disconnected).
2. **Determine edit**:
   - If AB is present: Remove AB.
   - If AB is absent: Add AB.
3. **Apply edit**: Modify the track map by removing or adding AB.
4. **Output final tracks**: List all tracks after the edit.

## Cautions
- Ensure the edit aligns with the pre-press relationship (direct/disconnected).
- Verify that the same button always applies the same edit (e.g., K1 consistently removes AB when direct).
- Current observations and environment feedback always override this skill.