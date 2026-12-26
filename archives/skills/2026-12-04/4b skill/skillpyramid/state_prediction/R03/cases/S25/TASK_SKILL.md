# Predict Track Map After Pressing K3

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict the track map after pressing K3, inspecting the station pair BE. The goal is to determine if BE is directly connected, indirectly connected, or disconnected before and after the press.

## Possible Strategies
1. **Confirm Initial State**: Start with the given initial observation of no tracks.  
2. **Apply K3 Press**: Toggle the track between B and E (BE) as per the inspection pair.  
3. **Classify Connectivity**: Determine the relationship (direct, indirect, disconnected) for BE before and after the press.  
4. **Verify Result**: Ensure the final track map aligns with the expected outcome.

## Retrieved Lessons
- **Toggle Logic**: Pressing K3 (BE) toggles the presence of the track between B and E. If the track is absent, it is added; if present, it is removed.  
- **Initial State**: The map starts with no tracks, so pressing K3 adds BE.  
- **Connectivity Rules**:  
  - **Direct**: Stations have a direct track.  
  - **Indirect**: Stations are connected via other stations.  
  - **Disconnected**: No route connects the stations.  

## Execution Checklist
1. **Confirm Initial State**:  
   - The initial track map is empty (`before: []`).  
   - BE is disconnected (no direct or indirect tracks).  

2. **Press K3**:  
   - Toggle the BE track. Since it is absent, it is added.  

3. **Classify BE After Press**:  
   - BE now has a direct track (added by K3).  

4. **Verify Final Map**:  
   - The final track map includes BE.  
   - Check if the goal (AB and DE) is achieved (not required here, as the task focuses on BE).  

## Cautions
- **Button Logic**: The effect of K3 depends on the current state of BE. If BE is already present, it is removed.  
- **Initial Observation**: Always prioritize the given `before` state (`[]`) over assumptions.  
- **Connectivity Check**: After adding BE, confirm that BE is directly connected (not indirectly via other tracks).  

Current observations and environment feedback always override this skill.