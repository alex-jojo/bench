# Predict Track Map After Pressing K2

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict the track map after pressing K2 (CD pair) by analyzing pre-press relationships and applying track edits based on the inspection pair's state.

## Possible Strategies
1. Classify the pre-press relationship of the CD pair (direct/indirect/disconnected) using the relationship-analyzer.
2. Apply the corresponding track edit (add/remove) for K2 based on the relationship type.
3. Update the track map with the resulting changes.

## Retrieved Lessons
- **state-prediction-r08-h06**: Use relationship-analyzer to determine relationship type for inspection pairs.
- **state-prediction-r08-h09**: Apply track edits (add/remove) based on pre-press relationship for K3 (BE) logic.
- **state-prediction-r08-h20**: Classify relationships (direct/indirect/disconnected) to determine edit actions.

## Execution Checklist
1. **Classify CD pair relationship**:
   - Check if direct track (CD) exists in current tracks: **No** (CD is not in [AB, AD, AE, BC, BD, BE, CE, DE]).
   - Determine relationship: **Disconnected** (no direct track, but connected via other stations? Wait: CE and DE exist, but C-D is not directly connected. Wait, CE and DE are present, but C-D is not directly connected. So CD is disconnected.
2. **Determine K2 edit action**:
   - For disconnected pairs, the button press adds the track.
3. **Apply track edit**:
   - Add track CD to the current map.

## Cautions
- Button action depends on pre-press relationship; track edits affect connectivity patterns.
- Ensure the track edit only targets the inspection pair (CD) and does not alter other tracks unless specified.
- Verify that the final track map includes all original tracks plus the added CD track.

Current observations and environment feedback always override this skill.