# Predict Track Map After K2 Press

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict the track map after pressing K2 (CD) by analyzing the pre-press relationship of the inspection pair CD and applying the appropriate track edit.

## Possible Strategies
1. Analyze the pre-press relationship of the CD pair to determine if it is direct, indirect, or disconnected.
2. Apply the corresponding track edit (add/remove) based on the relationship type and the rules for K2.
3. Update the track map with the resulting changes.

## Retrieved Lessons
- **state-prediction-r08-h06**: Use relationship-analyzer to determine the pre-press relationship for inspection pairs and apply track edits.
- **state-prediction-r08-h20**: Apply rules for direct/indirect/disconnected relationships to decide whether to add or remove tracks.

## Execution Checklist
1. **Check the pre-press relationship for CD**:
   - Current tracks: AB, AC, AD, BC, BD, CE, DE.
   - CD is not present, but C and D are connected via A or B (e.g., C-A-D or C-B-D).
   - Relationship: **indirect** (no direct track, but connected through other stations).

2. **Determine the edit action for K2**:
   - For indirect relationships, the edit is to **add** the track if it is not present.
   - Since CD is not in the current tracks, the action is to **add CD**.

3. **Apply the track edit**:
   - Add the track CD to the current map.
   - Resulting tracks: AB, AC, AD, BC, BD, CE, DE, CD.

## Cautions
- The same button (K2) and relationship (CD) always select the same edit (add CD in this case).
- Track edits only affect the specified pair and do not alter existing tracks unless explicitly modified.
- Always verify that the final track map aligns with the expected post-press state.