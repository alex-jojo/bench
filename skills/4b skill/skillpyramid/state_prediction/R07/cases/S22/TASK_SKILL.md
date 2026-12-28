# Predict Track Map After Pressing K3

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict the track map after pressing K3, considering the pre-press relationship of the inspection pair BE.

## Possible Strategies
1. Analyze the current track map to determine the pre-press relationship of BE (direct, indirect, or disconnected).
2. Apply the corresponding edit for K3 based on the classification.
3. Generate the final track map after the edit.

## Retrieved Lessons
- **Direct Relationship**: If BE is directly connected (track BE exists), the edit is to remove BE.
- **Indirect Relationship**: If BE is indirectly connected (no direct track but connected via other stations), the edit is to add BE.
- **Disconnected Relationship**: If BE is disconnected (no route connects B and E), the edit is to add a track connecting them.

## Execution Checklist
- **Current Tracks**: AB, AE, BC, BD, BE, CE, DE.
- **Inspection Pair**: BE.
- **Pre-Press Relationship**: Direct (track BE is present).
- **Edit for K3**: Remove track BE.
- **Final Tracks**: AB, AE, BC, BD, CE, DE.

## Cautions
- Conflicting information in retrieved skills may arise; prioritize the current track state over prior assumptions.
- Ensure the edit aligns with the pre-press relationship classification.
- Verify that the final track map reflects the correct addition or removal of the track.