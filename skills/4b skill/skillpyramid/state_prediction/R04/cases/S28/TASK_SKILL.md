# Predict Track Map After Pressing K2

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict the track map after pressing K2, considering the pre-press relationship of the inspection pair CD and applying the corresponding edit.

## Possible Strategies
1. Analyze the current track map to determine the pre-press relationship of CD (direct, indirect, or disconnected).
2. Apply the edit (add or remove track CD) based on the relationship classification.
3. Generate the updated track map after the edit.

## Retrieved Lessons
- **K2 (CD)**: When the relationship is disconnected, the edit is to add CD. When the relationship is direct, the edit is to remove CD.
- **Indirect Relationship**: If there is no direct track but an indirect path exists (e.g., through BC and BD), the relationship is classified as indirect.
- **Current Tracks**: AB, AD, AE, BC, BD, BE, CE, DE. CD is not present, but C is connected to B and D is connected to B, creating an indirect path.

## Execution Checklist
1. **Determine Pre-Press Relationship**:
   - Check if CD is present (direct).
   - If not present, check for an indirect path (e.g., through B).
   - Classify as indirect if an indirect path exists.

2. **Apply Edit**:
   - If the relationship is indirect, add CD to create a direct track.
   - If the relationship is disconnected, add CD.
   - If the relationship is direct, remove CD.

3. **Update Track Map**:
   - Add or remove CD based on the edit.
   - Output the updated track map.

## Cautions
- Ensure the pre-press relationship is correctly classified (direct, indirect, or disconnected) to determine the appropriate edit.
- The same button and relationship always select the same edit, so consistency in classification is critical.
- The edit may target any track on the map, not just the inspection pair's own track.

Current observations and environment feedback always override this skill.