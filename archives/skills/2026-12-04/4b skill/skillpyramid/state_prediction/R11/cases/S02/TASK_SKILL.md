# Track State Toggle for K2 (CD Pair)

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict the track map after pressing K2 (CD pair) and classify the connectivity of stations C and D before the action.

## Possible Strategies
1. **Identify the inspection pair** associated with K2 (CD).  
2. **Toggle the track** between C and D based on its current presence.  
3. **Classify the relationship** between C and D before the toggle (direct/indirect/disconnected).  
4. **Update the track map** after the toggle and verify the new state.  

## Retrieved Lessons
- **Track Toggle Rule**: Pressing K2 toggles the presence of the CD track. If CD is present, it is removed; if absent, it is added.  
- **Connectivity Classification**:  
  - **Direct**: A direct track (CD) exists between C and D.  
  - **Indirect**: Stations are connected via other tracks (e.g., C-A-D, C-B-D).  
  - **Disconnected**: No path exists between C and D.  

## Execution Checklist
1. **Check current track state**:  
   - Before pressing K2, CD is present in the track map (from initial observation: `["AB", "AC", "AD", "BD", "BE", "CD", "CE"]`).  
   - Therefore, pressing K2 removes CD.  

2. **Classify CD's connectivity before the press**:  
   - Direct: A direct track (CD) exists between C and D.  

3. **Apply the toggle action**:  
   - Remove CD from the track map.  

4. **Verify the updated track map**:  
   - After pressing K2, the track map becomes: `["AB", "AC", "AD", "BD", "BE", "CE"]`.  

## Cautions
- **Consistent Button Behavior**: Assume K2 always toggles the CD track as per the problem's constraints.  
- **Track Presence Check**: Verify the current state of CD before toggling to ensure accurate action.  
- **Unresolved Anomalies**: If the button press unexpectedly affects other tracks (e.g., CE), re-evaluate the toggle logic.  

Current observations and environment feedback always override this skill.