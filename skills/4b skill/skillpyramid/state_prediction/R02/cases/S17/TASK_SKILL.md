# Predict Track Map After Pressing K1

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict the track map after pressing K1, considering the pre-press relationship of the inspection pair AB.

## Possible Strategies
1. **Determine Pre-Press Relationship**: Check if AB is directly connected (present in tracks) or disconnected (not present).
2. **Apply Edit Based on Relationship**: 
   - If AB is **direct** (present), remove AB.
   - If AB is **disconnected** (not present), add AB.
3. **Update Track Map**: Modify the track list according to the applied edit.

## Retrieved Lessons
- **Relationship Classification**: Direct (AB present) → Remove AB; Disconnected (AB absent) → Add AB (from state-prediction-r02-h15).
- **Button Press Logic**: K1 always targets AB based on its relationship (state-prediction-r02-h20).
- **Track Modification**: Edits apply only to the inspection pair's track (state-prediction-r02-h13).

## Execution Checklist
1. **Check Initial Tracks**: Confirm AB is present in the before state.
2. **Classify Relationship**: 
   - If AB is present → Direct.
   - If AB is absent → Disconnected.
3. **Apply Edit**:
   - Direct → Remove AB.
   - Disconnected → Add AB.
4. **Output Updated Tracks**: List all tracks after the edit.

## Cautions
- Ensure the edit aligns with the pre-press relationship.
- Verify that the track map is updated correctly after the edit.
- The same button and relationship always select the same edit, even if the track is not present (e.g., remove CD even if not present, as per trajectory evidence).