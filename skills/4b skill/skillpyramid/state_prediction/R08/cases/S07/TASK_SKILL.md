# Predict Track Map for K3

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict the track map after pressing K3 (BE) by analyzing the pre-press relationship of BE and applying the corresponding track edit.

## Possible Strategies
1. Classify the pre-press relationship of BE (direct, indirect, or disconnected).
2. Determine the edit action (add or remove) based on the relationship.
3. Apply the edit to the current track map.

## Retrieved Lessons
- **state-prediction-r08-h09**: Analyze pre-press relationships for K3 (BE) and determine whether to add or remove the BE track.
- **state-prediction-r08-h02**: Apply track edits via relationship-analyzer for inspection pair BE.
- **state-prediction-r08-h20**: Use direct/indirect/disconnected rules to determine the edit action.

## Execution Checklist
1. **Classify BE's pre-press relationship**:
   - Check if a direct track (BE) exists in the current track map. Current tracks: AC, AD, AE, BD, CE, DE. No BE track exists.
   - Check if BE is connected via other stations (e.g., B-D-E). Yes, B is connected to D (BD), and D is connected to E (DE). Thus, BE is indirectly connected.
   - **Relationship: Indirect**.

2. **Determine edit action for K3**:
   - For indirect relationships, the edit is to **add** the direct track (BE).

3. **Apply the edit**:
   - Add the track BE to the current track map.

## Cautions
- Ensure the edit action aligns with the pre-press relationship classification.
- Verify that track additions/removals match the specified inspection pair (BE).
- The final track map should include all original tracks plus the newly added BE track.

Current observations and environment feedback always override this skill.