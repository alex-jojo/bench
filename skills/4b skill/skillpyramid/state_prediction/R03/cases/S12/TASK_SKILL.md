# Predict Track Map After K2 Press

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict the track map after pressing K2, considering the toggle effect on the inspection pair CD. Classify the pair before the press based on the current track state.

## Possible Strategies
- Identify the inspection pair for K2 (CD).
- Determine the current state of the CD track (present or absent).
- Toggle the CD track (remove if present, add if absent).
- List all remaining tracks after the toggle.

## Retrieved Lessons
- **Toggle Logic**: Pressing K2 toggles the presence of the track between C and D (CD). If CD is present, it is removed.
- **Classification Rules**: 
  - **Direct**: A direct track exists between the two stations.
  - **Indirect**: Stations are connected via other stations.
  - **Disconnected**: No route connects the stations.
- **State-Dependent Effects**: The same button may have different effects based on the current track state.

## Execution Checklist
1. **Identify Inspection Pair**: K2 corresponds to CD.
2. **Check Current State of CD**: CD is present in the initial tracks.
3. **Toggle CD Track**: Remove CD as it is present.
4. **List Remaining Tracks**: All original tracks except CD.

## Cautions
- The same button may have different effects based on the current track state. Always verify the inspection pair's current presence before toggling.
- The classification of the pair before the press depends on the initial track configuration. Ensure the current state is accurately assessed.
- The final track map must exclude the toggled track (CD) and include all other tracks.

Current observations and environment feedback always override this skill.