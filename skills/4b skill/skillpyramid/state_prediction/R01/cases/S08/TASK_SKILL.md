# Predict Track Map After K2 Press

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Determine the track map after pressing K2 (CD) by classifying the pre-press relationship of the inspection pair and applying the corresponding edit.

## Possible Strategies
1. Analyze the current tracks to classify the relationship between stations C and D.
2. Apply the edit (add/remove track) based on the classification.
3. Update the track map with the new track.

## Retrieved Lessons
- The inspection pair K2 (CD) is classified as **indirect** before the press because C and D are connected through B (BC and BD tracks exist).
- Pressing K2 adds a direct track between C and D to establish a direct connection.

## Execution Checklist
- **Classify relationship**: Check if C and D have a direct track (no) or are connected indirectly (yes via B).
- **Apply edit**: Add track CD to connect C and D directly.
- **Update track map**: Include CD in the final track list.

## Cautions
- Ensure the edit aligns with the classification (indirect → add direct track).
- Verify that the action space allows adding/removing tracks.
- Current observations and environment feedback always override this skill.