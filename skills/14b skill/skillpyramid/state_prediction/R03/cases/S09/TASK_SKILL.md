# Track Prediction After K3 Press

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict the track map after pressing K3 (BE inspection pair) based on the pre-press relationship between B and E (direct/indirect/disconnected).

## Possible Strategies
1. Classify the pre-press relationship between B and E (direct/indirect/disconnected).
2. Apply the state-dependent toggle logic from `button-toggle-state-dependent-track` to determine which track to modify.
3. Update the track map by adding/removing the identified track while preserving all others.

## Retrieved Lessons
- **button-toggle-state-dependent-track**: Toggle tracks based on pre-press relationship type (direct/indirect/disconnected).
- **state-prediction-r03-h03**: Button press effects depend on the station relationship state (e.g., K3 adds DE when BE is direct).

## Execution Checklist
1. **Classify BE relationship**:
   - **Direct**: BE track exists.
   - **Indirect**: B-E connected via other stations (e.g., B-D-E).
   - **Disconnected**: No path between B and E.
2. **Determine toggle action**:
   - **Direct**: Add a track connected to BE (e.g., DE).
   - **Indirect**: Remove a track connected to B or E (e.g., BD or DE).
   - **Disconnected**: Add BE directly.
3. **Update track map**:
   - Add the track if absent.
   - Remove the track if present.
   - Keep all other tracks unchanged.

## Cautions
- Relationship classification must be accurate (e.g., indirect via D-E path).
- Toggle action depends on exact relationship type (direct/indirect/disconnected).
- Existing tracks remain unchanged except for the toggled track.
- If multiple tracks could be toggled (e.g., BD or DE), use the most consistent historical pattern.

Current observations and environment feedback always override this skill.