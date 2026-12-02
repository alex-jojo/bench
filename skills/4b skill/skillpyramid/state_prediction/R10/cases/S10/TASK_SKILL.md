# Predict Track Map After K2 Press

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict the track map after pressing K2, considering the current state of tracks and the inspection pair CD.

## Possible Strategies
1. **Check Current State**: Verify if the CD track is present in the current observation.
2. **Apply K2 Action**: Since K2 is assigned to CD, pressing it will add CD if it's not present or remove it if it is.
3. **Generate Final Map**: Combine all existing tracks with the modified CD track.

## Retrieved Lessons
- **Track State Analysis**: Inspect the current state of the CD track (state-prediction-r10-h13).
- **Button Action Consistency**: Pressing K2 (CD) directly toggles the CD track (state-prediction-r10-h16).
- **Track Modification Logic**: The same button always selects the same edit (state-prediction-r10-h05).

## Execution Checklist
- **Check CD Presence**: The current tracks do not include CD (before: AC, AE, BC, BD, BE, CE, DE).
- **Apply K2 Action**: Add CD to the track map since it is not present.
- **Final Track Map**: Include all existing tracks plus CD.

## Cautions
- **Button Consistency**: Ensure K2 always toggles the CD track as per the inspection pair.
- **Track Presence Verification**: Double-check the current state before applying the action.
- **Anomalies**: While some trajectories show inconsistent effects, the problem states that the same button always selects the same edit. Adhere to this rule unless overridden by environment feedback.

Current observations and environment feedback always override this skill.