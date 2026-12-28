# Predict Track Map After K2 Press

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict the track map after pressing K2, identifying the pre-press relationship of the inspection pair CD and applying the corresponding edit.

## Possible Strategies
1. Analyze the current track map to determine the pre-press relationship of CD.
2. Apply the edit (add/remove track) based on the relationship.
3. Generate the final track map after the edit.

## Retrieved Lessons
- **K2 (CD) is direct**: The inspection pair CD has a direct track (CD is present in the initial tracks). Pressing K2 removes the direct track CD.
- **Rule**: If the inspection pair is direct, pressing the key removes the track between them.
- **Rule**: If the inspection pair is disconnected, pressing the key adds a track to connect them.

## Execution Checklist
- **Current Tracks**: AB, AC, AD, BD, BE, CD, DE.
- **Inspection Pair**: CD.
- **Pre-Press Relationship**: Direct (CD is present).
- **Edit**: Remove CD.
- **Final Tracks**: AB, AC, AD, BD, BE, DE.

## Cautions
- Ensure the retrieved skill logic is applied correctly, even if it contradicts initial observations. The same button and relationship always select the same edit.
- Verify that the current track map includes CD before the press.
- If the relationship is direct, the edit is to remove the track; if disconnected, the edit is to add a track.