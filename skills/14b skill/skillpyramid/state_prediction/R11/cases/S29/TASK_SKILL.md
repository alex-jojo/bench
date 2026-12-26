# Track Prediction for K1 Press  

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.  

## Purpose  
Predict the complete track map after pressing K1 (AB inspection pair) based on the pre-press relationship between A and B.  

## Possible Strategies  
1. **Classify AB Relationship**: Determine if AB is direct (track exists), indirect (connected via other stations), or disconnected (no route).  
2. **Apply K1 Rule**: Based on the relationship, apply the corresponding edit from retrieved rules.  
3. **Modify Track Map**: Add or remove the target track as per the rule, preserving all other tracks.  

## Retrieved Lessons  
- From **state-prediction-r11-h15**:  
  - **K1 (AB) when indirect**: Adds **BE** to connect B to E, indirectly aiding AB connectivity.  
- From **state-prediction-r11-h07**:  
  - **K1 (AB) when indirect**: Removes a track connected to A (e.g., AC) to break indirect paths.  
- From **state-prediction-r11-h10**:  
  - **K1 (AB) when indirect**: Adds **AB** to create a direct connection.  

**Conflict Resolution**: Prioritize rules with explicit evidence. The **h15** rule (adding BE) is supported by multiple steps in its trajectory, while **h07** and **h10** show conflicting behaviors.  

## Execution Checklist  
1. **Classify AB Relationship**:  
   - **Direct**: Track AB exists.  
   - **Indirect**: A and B are connected via other stations (e.g., A-C-B or A-D-B).  
   - **Disconnected**: No path between A and B.  
2. **Determine Edit Based on Relationship**:  
   - **Direct**: Remove AB (per h10).  
   - **Indirect**: Add BE (per h15).  
   - **Disconnected**: Remove CD (per h19).  
3. **Apply Edit**:  
   - For **Indirect** (current case): Add **BE** to the track list.  
   - Preserve all other tracks: AC, AD, BC, BD, DE.  

## Cautions  
- Relationship classification depends on full connectivity (not just direct tracks).  
- Edit rules may vary based on initial state; prioritize rules with explicit trajectory evidence.  
- Conflicting rules (e.g., h15 vs. h07) require selecting the most consistently supported action.  

Current observations and environment feedback always override this skill.