# Predict Track Map After Pressing K3

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict the track map after pressing K3, focusing on the inspection pair BE and its pre-press relationship.

## Possible Strategies
1. Determine the pre-press relationship of BE (disconnected, as no tracks exist initially).
2. Apply the K3 edit to add a track connected to BE (BE itself).
3. Verify the resulting track map after the edit.

## Retrieved Lessons
- **state-prediction-r03-h13**: If BE is disconnected (no track), pressing K3 adds BE.
- **state-prediction-r03-h04**: K3 adds BE when the inspection pair is disconnected.
- **state-prediction-r03-h19**: Disconnected relationships trigger adding the inspection pair track.

## Execution Checklist
- **State Check**: Confirm initial tracks are empty (`before`: `[]`).
- **Relationship Check**: BE is disconnected (no direct track).
- **Edit Action**: Add track BE.
- **Result Check**: After pressing K3, BE is present.

## Cautions
- Initial state overrides prior assumptions.
- Verify track presence before editing.
- If the environment feedback contradicts the skill, adapt the strategy.