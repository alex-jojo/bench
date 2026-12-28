# Predict Track Map After K1 Press

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict the track map after pressing K1 by determining the pre-press relationship of the inspection pair AB and applying the corresponding edit.

## Possible Strategies
1. Classify the pre-press relationship of AB as direct, indirect, or disconnected.
2. Apply the edit based on the classification (add/remove track).
3. Predict the resulting track map after the edit.

## Retrieved Lessons
- **Direct Relationship**: Add/remove the inspection pair's track (e.g., AB).
- **Indirect Relationship**: Add a track that connects the inspection pair through other stations (e.g., AC, CE).
- **Disconnected Relationship**: Add the inspection pair's track (e.g., BE).

## Execution Checklist
1. **Classify AB's relationship**: 
   - Check if AB is directly connected (present in tracks).
   - If not, check if there's an indirect path through other stations (e.g., A-C-B, A-D-B).
   - Determine if AB is **indirect** (connected via other stations) or **disconnected** (no path exists).
2. **Apply the edit**:
   - If **direct**: Remove AB.
   - If **indirect**: Add a track that connects A and B (e.g., AB, AC, CE).
   - If **disconnected**: Add AB.
3. **Predict the post-press track map**:
   - Include all existing tracks plus the edited track.

## Cautions
- Ensure the relationship classification is based on the current track map, not assumptions.
- Verify that the edit aligns with the inspection pair's status.
- The same button and relationship always select the same edit, but the trajectory may show exceptions.
- The initial observation shows AB is not directly connected but is indirectly connected via C or D, so the edit should be to add AB.

Current observations and environment feedback always override this skill.