# Button Press Track Prediction

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict the complete track map after one button press by evaluating the pre-press relationship (direct/indirect/disconnected) of the inspection pair and applying rule-based edits.

## Possible Strategies
1. **Identify the inspection pair** from the button press (K3 → BE).
2. **Classify the pre-press relationship** between the inspection pair's stations (B and E).
3. **Apply relationship-based modification rules**:
   - **Direct**: Remove the inspection pair's track (BE).
   - **Disconnected**: Add the inspection pair's track (BE) or peripheral tracks.
   - **Indirect**: No change (based on trajectory evidence).

## Retrieved Lessons
- **button-action-relationship-based-abstract-pattern**: Provides schema for relationship-based track modification prediction.
- **state-prediction-r04-h12**: Demonstrates that for K3 (BE) with indirect relationship, no change occurs.
- **state-prediction-r04-h19**: Confirms that for K3 (BE) with indirect relationship, no change is applied.

## Execution Checklist
1. **Classify the pre-press relationship** between B and E:
   - **Direct**: BE track exists.
   - **Indirect**: B and E are connected via other stations (e.g., B-C-E or B-D-E).
   - **Disconnected**: No path exists between B and E.
2. **Apply the rule for K3 (BE)**:
   - **Indirect**: No change to tracks.
   - **Direct**: Remove BE track.
   - **Disconnected**: Add BE track (or peripheral tracks, if evidence supports).
3. **Generate the updated track list** by applying the edit.

## Cautions
- Assumes consistent rule application for K3 (BE) based on trajectory evidence.
- May require pathfinding logic to classify indirect relationships.
- No rule table is provided, so decisions rely on observed patterns from retrieved skills.

Current observations and environment feedback always override this skill.