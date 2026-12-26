# Track Modification Prediction

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict the complete track map after one button press (K3) based on the pre-press relationship of its inspection pair (BE).

## Possible Strategies
1. **Classify Relationship**: Determine if BE is direct, indirect, or disconnected.
2. **Apply Rule**: Use button-specific rules for K3 based on the relationship:
   - **Direct (BE exists)**: Remove BE.
   - **Indirect (B-E connected via other stations)**: Remove a track from the indirect path (e.g., BC or CE).
   - **Disconnected (no path between B and E)**: Add DE.

## Retrieved Lessons
- **state-prediction-r03-h02**: When BE is direct, K3 removes BE. For indirect cases, the edit depends on the indirect path (e.g., removing BC if connected via C).
- **state-prediction-r03-h08**: For K3, if BE is indirectly connected via C, pressing K3 removes BC.
- **track-modification-abstract-r03**: For indirect relationships, remove a track from the existing indirect path.

## Execution Checklist
1. **Classify BE Relationship**:
   - **Direct**: BE exists in the current tracks.
   - **Indirect**: B and E are connected via other stations (e.g., B-C-E or B-A-E).
   - **Disconnected**: No path exists between B and E.

2. **Determine Edit**:
   - If **direct**: Remove BE.
   - If **indirect**: Remove a track from the indirect path (e.g., BC if connected via C).
   - If **disconnected**: Add DE.

3. **Update Track Map**:
   - Remove or add the identified track, keeping all other tracks unchanged.

## Cautions
- The exact track to remove during indirect connections may depend on the specific path (e.g., BC vs. CE).
- Rules are derived from limited examples and may not generalize perfectly.
- Always verify the pre-press relationship classification before applying edits.

Current observations and environment feedback always override this skill.