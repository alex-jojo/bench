# Predict Track Map After K1 Press

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict the track map after pressing K1, considering the pre-press relationship of the inspection pair AB and applying the rule that the same button and relationship always select the same edit.

## Possible Strategies
1. **Classify AB's Relationship**: Determine if AB is direct, indirect, or disconnected based on the current tracks.
2. **Apply the Edit**: Use the rule table to decide whether to add or remove AB based on its pre-press relationship.
3. **Generate Final Track Map**: Remove or add AB as per the edit and output the resulting track map.

## Retrieved Lessons
- **K1 (AB)**: If the relationship is disconnected, add AB. If direct, remove AB (as per state-prediction-r02-h15).
- **Consistency in Button Effects**: The same button and relationship always select the same edit (state-prediction-r02-h13).
- **Track Presence Matters**: The edit is determined by the pre-press state, not the current state (state-prediction-r02-h14).

## Execution Checklist
1. **Check Current Tracks**: Confirm AB is present in the initial tracks.
2. **Determine Relationship**: Since AB is present, the relationship is **direct**.
3. **Apply Edit**: Remove AB as per the rule for direct relationships.
4. **Generate Final Map**: Remove AB from the initial tracks and output the result.

## Cautions
- The same button and relationship always select the same edit, even if the track is already present.
- Ensure the edit is applied based on the pre-press state, not the current state.
- The final track map must reflect the correct edit applied to AB.

Current observations and environment feedback always override this skill.