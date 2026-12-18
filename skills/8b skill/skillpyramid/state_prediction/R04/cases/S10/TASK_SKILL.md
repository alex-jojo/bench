# Predict Track Map After Button Press

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict the track map state after pressing a button, including the effect of toggling the inspection pair's track and classifying the pre-press relationship.

## Possible Strategies
1. Verify the current track state for the inspection pair (CD for K2)
2. Classify the pre-press relationship as direct, indirect, or disconnected
3. Apply the toggle operation to the inspection pair's track
4. Predict the resulting track map state after the toggle

## Retrieved Lessons
- Use the inspection pair (CD for K2) to identify the target track
- Classify pre-press relationship based on track existence and connectivity
- Toggle the inspection pair's track while preserving other tracks

## Execution Checklist
- Confirm current tracks: AC, AE, BC, BD, BE, CE, DE
- Check if CD track exists: **No** (current tracks do not include CD)
- Classify pre-press relationship for CD: **Indirect** (connected via B)
- Apply K2 button's toggle operation: **Add CD track**
- Predict new track map: AC, AE, BC, BD, BE, CE, DE, CD

## Cautions
- Ensure only the inspection pair's track is toggled
- Preserve all non-target tracks
- Account for state changes affecting relationship classification
- Disconnected cases are theoretical; no observed examples in trajectories

Current observations and environment feedback always override this skill.