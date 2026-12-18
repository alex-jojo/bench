# Track Map Prediction for K1 Press

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict the track map after pressing K1 and classify the pre-press relationship of the inspection pair AB.

## Possible Strategies
1. **Classify Pre-Press Relationship**: Use track-presence-check to determine if AB is directly connected (track present), indirectly connected (connected via other tracks), or disconnected.  
2. **Apply K1 Edit Rule**: Based on the inspection pair AB, toggle the track associated with K1 (BE) as per the rule table.  
3. **Update Track Map**: Add or remove BE based on its presence in the current map.  

## Retrieved Lessons
- **state-prediction-r03-h11**: K1 toggles the track between A and B (AB). However, the inspection pair AB selects the relationship, and the edit rule for K1 is to toggle BE.  
- **state-prediction-r03-h09**: K1 adds AC when disconnected, but in this case, AB is present (direct connection).  
- **state-prediction-r03-h06**: K1 toggles BE regardless of the inspection pair's relationship.  

## Execution Checklist
- **Pre-Press Check**: Confirm AB is directly connected (track AB is present).  
- **Edit Rule**: Toggle BE (add if absent, remove if present).  
- **Post-Press Update**: Add BE to the track map.  

## Cautions
- Assumes K1 toggles BE as per the rule table, not AB.  
- Verify that BE is absent in the current map (it is not listed in the initial observation).  
- The inspection pair AB selects the relationship, but the edit targets BE.  

Current observations and environment feedback always override this skill.