# Button Press Track Toggle and Connectivity Classification

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict the track map after pressing a button and classify the connectivity of an inspection pair based on the pre-press state.

## Possible Strategies
1. **Identify the toggled track**: Use `inspection_pairs` to determine which track is affected by the button press (e.g., K3 → BE).
2. **Simulate the toggle**: Remove the track if it exists or add it if it does not in the current state.
3. **Classify connectivity**: Analyze the pre-press state to determine if the pair is direct (track exists), indirect (connected via other tracks), or disconnected (no path exists).

## Retrieved Lessons
- **Track Toggling**: The button press always toggles the track assigned to it (e.g., K3 toggles BE). Other tracks remain unchanged.
- **Connectivity Classification**: 
  - **Direct**: A direct track exists between the pair (e.g., BE is present).
  - **Indirect**: No direct track, but stations are connected via alternative paths (e.g., B-C-E or B-D-E).
  - **Disconnected**: No path exists between the stations (e.g., if BE is removed and no alternate routes exist).

## Execution Checklist
- **Pre-Press State**: Confirm the current tracks (e.g., BE is present in the initial observation).
- **Toggle Action**: K3 removes BE from the map.
- **Connectivity Check**: 
  - Before pressing K3, BE is present → **direct**.
  - After pressing K3, BE is removed. Check alternate paths (e.g., B-A-E, B-C-E, B-D-E) to determine if connectivity remains.

## Cautions
- **Pre-Press Only**: Classification is strictly based on the state **before** the button press, not after.
- **Alternate Paths**: Even if a direct track exists, indirect paths may still exist (e.g., BE is direct, but B-C-E is also a route).
- **Consistent Mapping**: Ensure the button-to-track mapping (e.g., K3 → BE) is correct as per `inspection_pairs`.

Current observations and environment feedback always override this skill.