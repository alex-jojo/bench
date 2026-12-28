# Predict Track Map After Pressing K1

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict the track map after pressing K1 by analyzing the pre-press relationship of inspection pair AB and applying the corresponding track edit.

## Possible Strategies
1. Analyze the pre-press relationship of AB (direct, indirect, or disconnected) using the relationship-analyzer.
2. Apply the track edit (add/remove) for K1 based on the relationship classification.
3. Update the track map accordingly and verify the result.

## Retrieved Lessons
- **state-prediction-r08-h06**: Use relationship-analyzer to determine the pre-press relationship for inspection pair AB.
- **state-prediction-r08-h20**: Apply direct/indirect/disconnected relationship rules to determine the track edit for K1.

## Execution Checklist
1. **Determine pre-press relationship for AB**:
   - Current tracks include AB (direct connection).
   - Relationship is **direct** (AB exists as a track).
2. **Apply track edit for K1**:
   - For direct relationships, the edit is to **remove** the track between the stations.
   - Remove track **AB** from the current map.
3. **Generate final track map**:
   - Remove AB from the list of tracks.
   - Final tracks: AC, AD, AE, BC, BD, BE, DE.

## Cautions
- Ensure the relationship classification is accurate before applying the edit.
- Verify that the edit targets the correct track (AB).
- Current observations and environment feedback always override this skill.