# Predict Track Map After K3 Press

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict the track map after pressing K3 (BE pair) based on current track states and button-press rules.

## Possible Strategies
1. Classify the connectivity of stations BE before the press.  
2. Apply the K3 toggle rule (add/remove BE track).  
3. Verify the resulting track map against the goal state.

## Retrieved Lessons
- **BE is indirect before press**: Current tracks (AB, AC, AD, AE, BC, CE, DE) allow a path from B to E via A-C-E, but no direct BE track exists.  
- **K3 toggles BE track**: Pressing K3 adds/removes the BE track, per the inspection pair rule.  

## Execution Checklist
1. **Classify BE pair**:  
   - Check if BE is directly connected (track present).  
   - If not, verify if stations are connected via other tracks (indirect).  
   - Confirm no path exists (disconnected).  
   - **Result**: BE is indirect (no direct track, connected via A-C-E).  

2. **Apply K3 toggle**:  
   - Check if BE track is present in current state.  
   - **Current state**: BE is absent.  
   - **Action**: Add BE track.  

3. **Generate final track map**:  
   - Add BE to the current tracks.  
   - **Final tracks**: AB, AC, AD, AE, BC, BE, CE, DE.  

## Cautions
- **Button effect ambiguity**: Some trajectories show K3 affecting non-pair tracks (e.g., removing CE), but the problem states the same button always selects the same edit. Proceed with the inspection pair rule.  
- **State dependency**: K3's effect depends on the current track state. Verify BE's presence before toggling.  
- **Goal alignment**: Ensure the final track map matches the goal state within the action budget.  

Current observations and environment feedback always override this skill.