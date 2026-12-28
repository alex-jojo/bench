# Predict Track Map After Pressing K2

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Determine the track map after pressing K2, considering the pre-press relationship of the inspection pair CD and applying the corresponding track modification.

## Possible Strategies
1. Analyze the current track configuration to classify the relationship between stations C and D.
2. Use the retrieved skill's classification (disconnected) to determine the edit action for K2.
3. Apply the edit (add/remove track) as specified by the retrieved skill's logic.

## Retrieved Lessons
- The inspection pair K2 (CD) is classified as **disconnected** before the press, requiring the addition of a track to connect them.
- Pressing K2 adds a track between C and B (BC) to connect C to the existing network, even if the track is not directly between the pair but through a common station (B).

## Execution Checklist
- **Classify CD relationship**: Check if there is a direct track between C and D. If not, verify if they are connected through other stations.
- **Apply K2 edit**: Add a track between C and B (BC) if the relationship is disconnected.
- **Update track map**: Include the new track in the final map while retaining all other existing tracks.

## Cautions
- The retrieved skill's classification (disconnected) may conflict with the current track configuration. Always verify the relationship based on the current observation.
- The same button and relationship always select the same edit, regardless of the current state. Follow the retrieved skill's logic for consistency.
- Ensure that the final track map includes all existing tracks plus the modified track from the press.