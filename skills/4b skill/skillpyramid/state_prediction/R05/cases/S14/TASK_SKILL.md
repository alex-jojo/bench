# Predict Track Map After Pressing K3

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict the track map after pressing K3, considering the pre-press relationship of the inspection pair BE and the action's effect on the track network.

## Possible Strategies
1. Assess the pre-press relationship between B and E.
2. Apply the action for K3 based on the relationship (add/remove track).
3. Generate the post-press track map.

## Retrieved Lessons
- **state-prediction-r05-h09**: When the inspection pair is direct (track exists), the action removes a track connected to one of the stations.
- **state-prediction-r05-h17**: The action for K3 targets tracks connected to B or E. If the pair is direct, the edit is to remove the existing track (BE).
- **state-prediction-r05-h19**: For K3 (BE), when the pair is direct, the button removes the existing track (BE).

## Execution Checklist
1. **Check pre-press relationship**: B and E are connected by BE (direct).
2. **Apply action**: Remove BE (direct relationship).
3. **Generate post-press track map**: Remove BE from the before tracks.

## Cautions
- The same button and relationship always select the same edit, but the action's effect depends on the pre-press state.
- Ensure the inspection pair is correctly mapped to the relationship.
- Current observations and environment feedback always override this skill.