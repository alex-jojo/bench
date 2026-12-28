# Predict Track Map After Pressing K2

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict the track map after pressing K2, focusing on the inspection pair CD and applying the rule for K2's edit based on the pre-press relationship.

## Possible Strategies
1. **Classify CD's pre-press relationship**: Determine if CD is direct, indirect, or disconnected.
2. **Apply K2's rule**: If CD is direct, remove a track connected to CD (e.g., AD).
3. **Generate the updated track map**: Remove the identified track from the initial state.

## Retrieved Lessons
- **K2 (CD) is direct**: CD is already present in the initial state (before: CD is present).
- **Edit for K2**: Remove a track connected to CD (e.g., AD, BD, or DE).
- **Consistent rule**: When the inspection pair is direct, the action is to remove a track connected to the pair.

## Execution Checklist
- **Current tracks**: AB, AC, AD, BD, BE, CD, DE.
- **Pre-press relationship for CD**: Direct (CD is present).
- **Edit for K2**: Remove a track connected to CD. The example in the retrieved skill suggests removing AD.
- **Post-press tracks**: AB, AC, BD, BE, CD, DE.

## Cautions
- Ensure the edit targets a track connected to CD (e.g., AD, BD, DE), not CD itself.
- Verify the initial track list before applying the edit.
- The same button and relationship always select the same edit, so consistency is key.