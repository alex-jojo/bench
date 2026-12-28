# Predict Track Map After Pressing K3

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict the track map after pressing K3 by determining the pre-press relationship of the inspection pair BE and applying the corresponding track edit.

## Possible Strategies
1. Analyze the current track map to determine the pre-press relationship of BE (direct/indirect/disconnected).
2. Apply the rule for K3 based on the pre-press relationship:
   - If direct: remove the BE track.
   - If indirect: add a track that connects BE indirectly.
   - If disconnected: add a track to connect BE.
3. Generate the updated track map after the edit.

## Retrieved Lessons
- **state-prediction-r12-h18**: Uses button-press-track-edit to determine edits based on pre-press relationships.
- **state-prediction-r12-h15**: Analyzes pre-press relationships to apply track edits for button presses.
- **state-prediction-r12-h01**: Delegates to button-press-track-edit for consistent track edit logic.

## Execution Checklist
1. **Identify pre-press relationship of BE**:
   - Check if BE is directly connected (track exists).
   - Current tracks include BE → relationship is **direct**.
2. **Apply K3 edit**:
   - Since BE is direct, **remove the BE track**.
3. **Generate updated track map**:
   - Remove BE from the current tracks.
   - Final tracks: AB, AC, AE, BC, BD, CD, CE, DE.

## Cautions
- The same button and relationship always select the same edit.
- The action may have different effects in different states (e.g., adding a track unrelated to BE in some cases).
- Current observations and environment feedback always override this skill.