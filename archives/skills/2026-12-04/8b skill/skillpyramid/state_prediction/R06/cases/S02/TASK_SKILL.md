# Track State Prediction After Button Press

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict the track map and classify the station pair's relationship (direct/indirect/disconnected) after pressing a button, considering track toggling and connectivity changes.

## Possible Strategies
1. **Identify the Track**: Use `inspection_pairs` to determine the track associated with the pressed button (e.g., K2 → CD).  
2. **Check Current State**: Verify if the track exists in the current track list.  
3. **Toggle the Track**: Remove the track if it exists (as K2 toggles CD).  
4. **Analyze Connectivity**: Classify the pair based on the updated track list.  

## Retrieved Lessons
- **Track Toggling**: Pressing a button (e.g., K2) removes the track between its assigned stations (CD) if it exists.  
- **Connectivity Rules**:  
  - **Direct**: A direct track exists (e.g., CD is present).  
  - **Indirect**: No direct track, but stations are connected via other tracks.  
  - **Disconnected**: No route exists.  

## Execution Checklist
- **Before Pressing K2**:  
  - Confirm CD is in the current track list (`before` contains CD).  
  - Classify CD as **direct** (direct track exists).  
- **After Toggling K2**:  
  - Remove CD from the track list.  
  - Re-evaluate connectivity for CD (now disconnected, as CD is removed and no alternative routes exist).  

## Cautions
- Ensure the toggle only affects the assigned track (CD).  
- Do not assume indirect routes unless explicitly validated.  
- The classification before the press is **direct** (CD exists), but after removal, it becomes **disconnected**.  

Current observations and environment feedback always override this skill.