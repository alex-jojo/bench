# Predict Track Map After K3 Press

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict the track map after pressing K3, considering the current state and the fixed relationship between the button and station pair.

## Possible Strategies
1. **Identify Current State**: Check if the station pair BE is present in the current track map.
2. **Apply Button Action**: Based on the fixed relationship, toggle the track between BE. If BE is present, remove it; if not, add it.
3. **Generate Updated Track Map**: Update the track map accordingly and output the final state.

## Retrieved Lessons
- **Track State Analysis**: The state of the track between BE determines the action (state-prediction-r10-h13).
- **Button-Action Consistency**: The same button and relationship always select the same edit (state-prediction-r10-h16).
- **Track Modification Logic**: Pressing K3 removes BE if it is present (state-prediction-r10-h18).

## Execution Checklist
1. **Check Current Tracks**: Verify if BE is present in the initial track list.
2. **Determine Action**: If BE is present, remove it; if not, add it.
3. **Update Track Map**: Remove or add BE as per the determined action.
4. **Output Final State**: List all tracks after the action, ensuring BE is either removed or added.

## Cautions
- The same button and relationship always select the same edit, so the action is deterministic.
- Current track state determines whether BE is added or removed.
- If the initial state includes BE, pressing K3 will remove it, leading to a disconnected state for BE.
- Always verify the final track map against the problem's rules and constraints.