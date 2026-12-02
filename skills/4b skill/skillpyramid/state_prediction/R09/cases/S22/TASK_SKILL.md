# Track Prediction for K3 Press

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict the track map after pressing K3, which toggles the BE track's presence. Inspect the state of BE before the press and verify the resulting configuration.

## Possible Strategies
1. **Check Current State**: Determine if BE is directly connected (present) or indirectly connected (via other tracks) before pressing K3.  
2. **Toggle BE Track**: Press K3 to remove BE if it is present, or add it if it is absent.  
3. **Verify Updated Map**: Confirm the new track configuration after the toggle, ensuring consistency with the inspection_pairs rules.

## Retrieved Lessons
- **Toggle Behavior**: Pressing K3 (BE) toggles the presence of the BE track (state-prediction-r09-h12).  
- **Track State Analysis**: Before pressing K3, BE is directly connected (present) in the current tracks (AB, AE, BC, BD, BE, CE, DE) (state-prediction-r09-h08).  

## Execution Checklist
1. **Inspect BE Pair**:  
   - Current tracks include BE (direct connection).  
   - Classify BE as "direct" before the press.  
2. **Apply K3 Press**:  
   - Toggle BE track: Remove BE from the map.  
3. **Validate Updated Map**:  
   - Confirm BE is no longer present in the tracks.  
   - Verify remaining tracks: AB, AE, BC, BD, CE, DE.  

## Cautions
- **Consistent Button Effect**: K3 always toggles the BE track, but environment feedback may override assumptions.  
- **Unresolved Cases**: Pressing K3 may indirectly affect other tracks (e.g., BC, BD) in some states, though the primary effect is on BE.  
- **Goal Alignment**: Ensure the final track configuration matches the goal (AB, AE, BC, BD, CE, DE) within the action budget.  

Current observations and environment feedback always override this skill.