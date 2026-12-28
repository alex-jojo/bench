# Predict Track Map After Pressing K3

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict the track map after pressing K3 (BE) based on the pre-press relationship of the inspection pair and apply the corresponding edit.

## Possible Strategies
1. Analyze the current track map to determine the pre-press relationship of BE (direct, indirect, or disconnected).
2. Apply the edit for K3 based on the relationship (add/remove track).
3. Output the updated track map after the edit.

## Retrieved Lessons
- **K3 (BE)**: When the pair is **disconnected**, the edit is to **add a track connected to B or E** (e.g., **DE**).
- **Relationship classification**: Disconnected means no direct track or path exists between B and E.
- **Track analysis**: Existing tracks (AB, AD, BC, BD, CE, DE) indicate a path from B to E via D, but the retrieved skill classifies this as disconnected.

## Execution Checklist
1. **Check current tracks**: Confirm the presence of tracks AB, AD, BC, BD, CE, DE.
2. **Determine relationship**: 
   - **Direct**: Track BE exists.
   - **Indirect**: Path exists via other stations (e.g., B-D-E).
   - **Disconnected**: No direct track or path.
3. **Apply edit**:
   - If **disconnected**, add a track connected to B or E (e.g., **DE**).
   - If **direct**, remove the track BE.
4. **Update track map**: Include the edited track in the final map.

## Cautions
- Ensure the relationship classification is based on the current track map, not prior states.
- Verify that the edit aligns with the button's rules for the identified relationship.
- The retrieved skill may classify the relationship as disconnected even if a path exists, so double-check the track connections.