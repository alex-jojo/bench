# Track State Prediction for K3 (BE) Toggle

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predicts the track map after pressing K3 (BE) by analyzing the connectivity state of station pair BE before the toggle, using track relationship classification.

## Possible Strategies
1. **Classify Pre-Press State**: Use track relationship analysis to determine if BE is direct, indirect, or disconnected before pressing K3.
2. **Apply Toggle Logic**: Since K3 toggles the BE track, determine if it should be added or removed based on current tracks.
3. **Predict Post-Press State**: Calculate the new track configuration and updated connectivity classification after the toggle.

## Retrieved Lessons
- **K3 Toggle Behavior**: K3 adds the BE track if absent, removes it if present (from state-prediction-r04-h09).
- **Indirect Path Detection**: BE is connected via B-D-E path (from state-prediction-r04-h11).
- **Track Relationship Classification**: Classify based on pre-toggle state (from track-toggle-connectivity-classification).

## Execution Checklist
- **Verify Current Tracks**: Confirm BE is absent in `["AB", "AD", "BC", "BD", "CE", "DE"]`.
- **Check Indirect Path**: Confirm B-D-E route exists (BD and DE tracks present).
- **Apply Toggle**: Add BE track (since it is absent).
- **Update Track List**: New tracks = ["AB", "AD", "BC", "BD", "CE", "DE", "BE"].
- **Classify Post-Press**: BE is now direct (track exists).

## Cautions
- Assumes K3 only affects BE track (no cascading effects).
- Requires accurate initial connectivity assessment (B-D-E path must be valid).
- No validation for unexpected track modifications.

Current observations and environment feedback always override this skill.