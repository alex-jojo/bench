# Predict Track Map After Pressing K3

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Determine the track map after pressing button K3 (BE) based on the pre-press relationship of the inspection pair BE.

## Possible Strategies
1. Identify the pre-press relationship of BE (direct, indirect, or disconnected).
2. Apply the corresponding edit (add or remove a track) based on the relationship.
3. Update the track map accordingly.

## Retrieved Lessons
- When the inspection pair is **direct** (track exists), the edit is to **remove** the track.
- When the inspection pair is **disconnected** (no route exists), the edit is to **add** a track.
- The same button and relationship always select the same edit.

## Execution Checklist
- **Step 1:** Check if BE is present in the current tracks. If present, the relationship is **direct**.
- **Step 2:** Since the relationship is **direct**, the edit is to **remove** the track BE.
- **Step 3:** Update the track map by removing BE from the current list of tracks.

## Cautions
- Ensure the current track list is accurate and up-to-date.
- The edit must target the correct track (BE) based on the inspection pair.
- If the pre-press relationship is unclear, recheck the track connections.