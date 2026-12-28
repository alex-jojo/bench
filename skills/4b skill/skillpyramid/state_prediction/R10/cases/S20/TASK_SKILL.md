# Predict Track Map After K2 Press

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict the track map after pressing K2 by determining the pre-press relationship of the inspection pair CD and applying the corresponding edit.

## Possible Strategies
1. Analyze the initial track map to determine the relationship (direct, indirect, disconnected) between stations C and D.
2. Apply the edit based on the relationship: add the track CD if indirect, remove it if direct.
3. Update the track map with the resulting changes.

## Retrieved Lessons
- **Relationship Determination**: Check if the inspection pair (CD) has a direct track. If not, check for indirect connections through other stations.
- **Edit Action**: If the relationship is indirect, add the track CD. If direct, remove it.
- **Consistent Edit**: The same button and relationship always select the same edit, though trajectory analysis may show exceptions.

## Execution Checklist
- **Step 1**: Confirm the initial track map does not include CD (pre-press state: CD is absent).
- **Step 2**: Determine the relationship between C and D. Since CD is not present but C and D are connected via A (AC, AD), B (BC, BD), or E (CE, DE), the relationship is **indirect**.
- **Step 3**: Apply the edit to add CD (as per the indirect relationship rule).
- **Step 4**: Update the track map to include CD.

## Cautions
- Ensure the edit is applied to the correct track based on the pre-press relationship.
- Verify that the same button and relationship always select the same edit, though trajectory analysis may show exceptions.
- Current observations and environment feedback always override this skill.