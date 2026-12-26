# Track Map Prediction Skill

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict the track map after pressing K3 by toggling the track between stations B and E, and classify the pair BE before the press as direct, indirect, or disconnected.

## Possible Strategies
1. Identify the station pair for K3 (BE) from the inspection_pairs mapping.
2. Check the current track state to determine if BE is present (direct), connected via other stations (indirect), or not connected (disconnected).
3. Toggle the presence of BE based on the current state.
4. Generate the updated track list after the toggle.

## Retrieved Lessons
- **Toggle Logic**: Pressing K3 toggles the presence of the track between B and E (state-prediction-r09-h12).
- **Classification Rules**: Before pressing, classify BE as direct if the track exists, indirect if connected via other stations, or disconnected if neither exists (state-prediction-r09-h08).

## Execution Checklist
1. **Identify Pair**: Confirm K3 corresponds to stations B and E.
2. **Check Current State**: 
   - If BE is in the current track list, it is **direct**.
   - If BE is not present but connected via other stations (e.g., B-C-D-E), it is **indirect**.
   - If BE is not present and no indirect path exists, it is **disconnected**.
3. **Toggle Track**: 
   - If BE is present, remove it.
   - If BE is absent, add it.
4. **Update Track List**: Generate the final track list after the toggle.

## Cautions
- Button effects depend on the current track state; verify track presence before toggling.
- The same button (K3) always applies the same edit (toggle BE), but inconsistent behavior may occur in some states.
- Always prioritize the current observation over prior trajectories or retrieved skill assumptions.

Current observations and environment feedback always override this skill.