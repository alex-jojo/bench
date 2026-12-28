# Predict Track Map After Pressing K2

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict the track map after pressing K2 by determining the pre-press relationship of the inspection pair CD and applying the corresponding edit.

## Possible Strategies
1. Analyze the initial track map to determine if CD is directly connected (present) or indirectly connected (via other stations).
2. Classify the relationship of CD as direct, indirect, or disconnected based on the initial tracks.
3. Apply the edit (add or remove) based on the relationship, following the rule that the same button and relationship always select the same edit.

## Retrieved Lessons
- **state-prediction-r10-h16**: The pre-press relationship for K2 (CD) is direct if CD is present. However, in the initial tracks, CD is not present, so the relationship is indirect.
- **state-prediction-r10-h01**: The relationship determines the edit. If the relationship is indirect, the edit is to add the inspection pair track (CD).
- **state-prediction-r10-h14**: The edit for K2 is to remove CD if present (direct), but in this case, CD is not present, so the relationship is indirect.

## Execution Checklist
1. **Check Initial Tracks**: Confirm that CD is not present in the initial track map (AB, AC, BC, BD, CE, DE).
2. **Determine Relationship**: Since CD is not directly connected but C and D are connected via B (BC and BD), the relationship is **indirect**.
3. **Apply Edit**: Based on the indirect relationship, the edit is to **add** the track CD.
4. **Verify Edit**: Ensure that the edit is applied to the track map, resulting in the addition of CD.

## Cautions
- The edit may target a track unrelated to the inspection pair, requiring verification against the current track map.
- The trajectory may show conflicting steps (e.g., removing DE instead of adding CD), but the rules prioritize the relationship over the trajectory.
- The same button and relationship always select the same edit, so the relationship classification is critical.

Current observations and environment feedback always override this skill.