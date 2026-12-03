# Track Relationship Classification  

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.  

## Purpose  
Classify the relationship between stations in an inspection pair (direct, indirect, disconnected) before a button press, based on the current track map and toggle rules.  

## Possible Strategies  
1. **Verify current track configuration**: Confirm existing tracks in the pre-press state (e.g., AB, AC, AD, AE, BC, BD, BE, CD).  
2. **Evaluate button's track toggle effect**: For K1 (AB), check if the track AB is present (it is) and determine how its removal would affect connectivity.  
3. **Classify connectivity status**:  
   - **Direct**: Track exists (AB is present).  
   - **Indirect**: Track is absent but stations are connected via other tracks (not applicable here).  
   - **Disconnected**: Track is absent and no indirect path exists (not applicable here).  

## Retrieved Lessons  
- **track-toggle-classification**: Uses track toggling rules and pre-press map state to determine relationships. The inspection pair AB is already directly connected (track AB exists), so pressing K1 will remove it. The classification focuses on the pre-press state, not the post-press outcome.  

## Execution Checklist  
- **State Check**: Confirm current tracks include AB (yes).  
- **Decision Point**: Since AB is directly connected (track exists), the classification is "direct" before pressing K1.  
- **Action Compatibility**: No specific commands required (action_space is empty).  

## Cautions  
- Assumes K1 consistently toggles the AB track.  
- Requires accurate tracking of existing connections (e.g., AB is present).  
- Must distinguish between direct and indirect routes (AB is direct, no indirect path exists here).  

Current observations and environment feedback always override this skill.