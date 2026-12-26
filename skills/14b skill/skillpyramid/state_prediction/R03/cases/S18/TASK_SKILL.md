# Track Prediction After K1 Press

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict the complete track map after one K1 button press, considering the pre-press relationship of AB (direct/indirect/disconnected)

## Possible Strategies
1. Classify AB's relationship before the press
2. Apply the rule-defined edit for K1 based on that relationship
3. Compute the new track set by applying the edit

## Retrieved Lessons
- When AB is **direct** (track AB exists), pressing K1 **removes a track connected to A or B** (e.g., AD in trajectory H02). This is supported by state-prediction-r03-h02 and state-prediction-r03-h08.
- When AB is **indirect** (connected via other stations), K1 may remove tracks like BE (state-prediction-r03-h05).
- When AB is **disconnected**, K1 adds a track connected to A or B (e.g., AC in trajectory H02).

## Execution Checklist
1. **Classify AB's relationship**:
   - **Direct**: AB is present in the initial tracks
   - **Indirect**: AB is not present but connected through other stations
   - **Disconnected**: No path exists between A and B

2. **Apply the K1 edit** based on the relationship:
   - **Direct**: Remove a track connected to A or B (e.g., AD)
   - **Indirect**: Remove a track involved in the indirect path (e.g., BE)
   - **Disconnected**: Add a track connected to A or B (e.g., AC)

3. **Update the track set** by applying the edit exactly once.

## Cautions
- The exact target track for removal (e.g., AD vs. BC) depends on the map's current state and is not explicitly defined by the rules.
- Conflicting evidence exists in some retrieved skills (e.g., K1 removing AB directly vs. removing connected tracks). Prioritize the most consistent rule from state-prediction-r03-h02.
- Always verify the pre-press relationship before applying the edit.

Current observations and environment feedback always override this skill.