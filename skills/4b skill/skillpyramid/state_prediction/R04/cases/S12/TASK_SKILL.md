# Predict Track Map After Pressing K2

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict the track map after pressing K2, focusing on the inspection pair CD and its pre-press relationship.

## Possible Strategies
1. **Classify the pre-press relationship of CD**: Determine if CD is direct, indirect, or disconnected.
2. **Apply the edit for K2**: Based on the relationship, either add or remove the track CD.
3. **Generate the final track map**: Remove CD if the relationship is direct, or add CD if disconnected.

## Retrieved Lessons
- **K2 (CD)**: If the relationship is **direct** (track exists), the edit is to **remove CD** (state-prediction-r04-h09).
- **Track presence determines direct connection**: CD is present in the initial state, so the relationship is **direct** (state-prediction-r04-h18).
- **Consistent rule application**: The same button and relationship always select the same edit (state-prediction-r04-h10).

## Execution Checklist
- **Check initial track state**: CD is present in the initial map.
- **Classify relationship**: Since CD exists, the relationship is **direct**.
- **Apply edit**: Remove CD.
- **Generate final map**: Remove CD from the initial tracks.

## Cautions
- The same button and relationship always select the same edit. Track presence directly determines the relationship classification.
- If CD were absent, the relationship would be **disconnected**, and the edit would add CD. However, in this case, CD is present, so it is removed.
- The final track map must exclude CD after the edit.

Current observations and environment feedback always override this skill.