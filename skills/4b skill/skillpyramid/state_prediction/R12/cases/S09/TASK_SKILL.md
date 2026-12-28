# Predict Track Map for K3

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict the track map after pressing K3 based on the pre-press relationship of the inspection pair BE.

## Possible Strategies
1. Analyze the current track map to determine the pre-press relationship of BE (direct/indirect/disconnected).
2. Apply the edit for K3 based on the determined relationship.
3. Update the track map with the applied edit.

## Retrieved Lessons
- **state-prediction-r12-h08**: K3 (BE) adds a track that indirectly connects BE when the relationship is indirect.
- **state-prediction-r12-h10**: K3 (BE) adds BD when the relationship is indirect.
- **state-prediction-r12-h16**: Edits follow relationship-based logic (direct → remove, indirect → add, disconnected → connect).

## Execution Checklist
1. **Determine the pre-press relationship of BE**:
   - Current tracks: AB, AD, BC, BD, CE, DE.
   - BE is not directly connected (no BE track).
   - Indirect path exists via BD (B-D) and DE (D-E), or BC (B-C) and CE (C-E).
   - **Relationship: Indirect**.

2. **Identify the edit for K3**:
   - For K3 (BE), if the relationship is indirect, add a track that indirectly connects BE.
   - According to rules, the edit is to **add BD**.

3. **Apply the edit**:
   - BD is already present in the current track map.
   - Adding BD again does not change the map (no track is added or removed).

## Cautions
- The same button and relationship always select the same edit, but the effect may vary based on the current state of the track map.
- If the target track is already present, the edit does not alter the map.
- Always verify that the final track map reflects the desired connectivity after applying the edit.

Current observations and environment feedback always override this skill.