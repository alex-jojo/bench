# Predict Track Map After K1 Press

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict the track map after pressing K1, considering the current state of the map and the inspection pair AB.

## Possible Strategies
1. **Check the current presence of track AB** in the initial observation.
2. **Toggle the presence of AB** based on its initial state: if present, remove it; if absent, add it.
3. **Verify the classification** of the pair AB before the press (direct, indirect, or disconnected).

## Retrieved Lessons
- **state-prediction-r12-h13**: Pressing K1 toggles the presence of track AB. However, the button's effect may depend on the current map state.
- **state-prediction-r12-h12**: Pressing K1 adds AB when it is not present, making A and B directly connected.
- **state-prediction-r12-h09**: Button actions are context-dependent, but the primary effect is toggling the inspection pair's track.

## Execution Checklist
- **Current State Check**: Confirm whether AB is present in the initial track list.
- **Toggle Logic**: If AB is present, remove it; if absent, add it.
- **Classification**: Classify AB before the press as direct (present), indirect (connected via other tracks), or disconnected (no connection).
- **Final Map Update**: Remove or add AB as per the toggle logic and output the updated track list.

## Cautions
- Button effects may vary based on the map's current state, as seen in inconsistent trajectory examples.
- Always verify the initial presence of AB before applying the toggle.
- The classification of AB (direct/indirect/disconnected) depends on the current track configuration.
- Current observations and environment feedback always override this skill.