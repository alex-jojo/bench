# Predict Track Map After K3 Press

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Determine the track map after pressing K3 by analyzing the pre-press relationship of the inspection pair BE and applying the rule that the same button and relationship always select the same edit.

## Possible Strategies
1. Analyze the pre-press relationship of the inspection pair BE (K3) to decide whether to add or remove a track.
2. Use the rule that the same button and relationship always select the same edit (add or remove a track).
3. Apply the edit to the track map based on the pre-press relationship.

## Retrieved Lessons
- The pre-press relationship for BE is **direct** (since BE is already present in the initial tracks).
- The rule states that if the inspection pair is directly connected, the edit is to **remove** the track.
- The same button and relationship always select the same edit, so the action for K3 is to **remove** the track BE.

## Execution Checklist
- **Check pre-press relationship**: BE is directly connected (present in initial tracks).
- **Apply edit**: Remove the track BE.
- **Update track map**: Remove BE from the initial tracks.

## Cautions
- Ensure the pre-press relationship is correctly identified based on the initial track map.
- The edit must target the correct track (BE) as per the inspection pair.
- The same button and relationship always select the same edit, so the action is consistent regardless of the state.