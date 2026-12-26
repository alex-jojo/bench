# Predict Track Map After Pressing K3

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict the track map after pressing K3 and classify the BE pair before the press, considering the current state of the track network.

## Possible Strategies
1. **Classify BE Pair**: Check if BE is directly connected, indirectly connected, or disconnected before pressing K3.
2. **Toggle Track**: Press K3 to add or remove the BE track based on its current presence.
3. **Update Track Map**: Adjust the track map by removing BE if it exists, or adding it if it does not.

## Retrieved Lessons
- **Toggle Logic**: Pressing K3 (BE) toggles the presence of the BE track (state-prediction-r12-h12).
- **State Dependency**: The button's effect depends on the current map state (state-prediction-r12-h09).
- **Classification Rules**: 
  - Direct: Track exists between stations.
  - Indirect: Stations are connected via other stations.
  - Disconnected: No route connects stations.

## Execution Checklist
1. **Check Current Tracks**: Verify if BE is present in the current track list.
2. **Classify BE Pair**:
   - If BE is present: Classify as "direct".
   - If BE is absent: Check for indirect connections (e.g., via A, C, D) and classify accordingly.
3. **Toggle Track**:
   - If BE is present: Remove BE from the track map.
   - If BE is absent: Add BE to the track map.
4. **Update Track Map**: Remove or add BE as determined in step 3.
5. **Verify Final State**: Ensure the track map reflects the toggled state of BE.

## Cautions
- **State Dependency**: The button's effect may vary based on the current map state. For example, pressing K3 may toggle BE or affect other tracks (e.g., BD) depending on the context.
- **Inconsistent Behavior**: Some steps in the trajectory show conflicting outcomes (e.g., K3 adding BD instead of BE), suggesting the button's effect may not strictly follow the inspection pair in all cases.
- **Goal Alignment**: Ensure the final track map aligns with the task's goal (e.g., achieving specific connections within the action budget).

Current observations and environment feedback always override this skill.