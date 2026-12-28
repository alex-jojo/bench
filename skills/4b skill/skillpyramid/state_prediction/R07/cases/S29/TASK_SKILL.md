# Predict Track Map After Pressing K1

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict the track map after pressing K1 (AB) based on the pre-press relationship of the inspection pair and apply the corresponding edit.

## Possible Strategies
1. Analyze the current track map to determine the relationship of AB (direct, indirect, or disconnected).
2. Apply the edit based on the relationship: add a direct track if indirect, remove the track if direct, or add a connecting track if disconnected.
3. Predict the resulting track map after the edit.

## Retrieved Lessons
- **Indirect Relationship**: Add a direct track between the two stations (e.g., AB).
- **Disconnected Relationship**: Add a track connecting one of the stations to another (e.g., AC, AD, BC, BD).
- **Direct Relationship**: Remove the track (e.g., AB).

## Execution Checklist
1. **Check Current Tracks**: The initial tracks are AC, AD, BC, BD, DE. AB is not present.
2. **Determine Relationship**: A and B are connected via C and D (indirect).
3. **Apply Edit**: Add the direct track AB.
4. **Predict Result**: The track map after pressing K1 includes AC, AD, BC, BD, DE, and AB.

## Cautions
- Ensure the relationship is correctly classified as indirect or disconnected.
- Avoid assuming the edit targets tracks unrelated to the inspection pair.
- The same button and relationship always select the same edit, so consistency in classification is crucial.