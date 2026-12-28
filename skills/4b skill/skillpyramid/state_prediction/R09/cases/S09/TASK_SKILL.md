# Predict K3 Press Track Map

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict the track map after pressing K3 (BE) based on the pre-press relationship of the inspection pair and the rule that the edit targets the inspection pair.

## Possible Strategies
1. Check if BE is present in the initial tracks.  
2. Classify the relationship between B and E (disconnected).  
3. Apply the rule that K3 adds the track BE when the relationship is disconnected.  
4. Confirm no conflicting actions (e.g., removing AD) that contradict the inspection pair logic.  

## Retrieved Lessons
- **state-prediction-r09-h05**: K3 adds BE when disconnected (BE is not present in initial tracks).  
- **state-prediction-r09-h06**: Conflicting actions (e.g., removing AD) may occur but should be ignored if the edit strictly targets the inspection pair.  
- **state-prediction-r09-h19**: K3 adds BE when disconnected, aligning with the trajectory where BE is added in step 4.  

## Execution Checklist
1. **Check pre-press relationship**:  
   - Initial tracks: AB, AD, BC, BD, CE, DE.  
   - BE is not present, so B and E are **disconnected**.  
2. **Apply K3 edit**:  
   - Add track BE to connect B and E.  
3. **Verify other tracks**:  
   - Ensure AB, AD, BC, BD, CE, DE remain unchanged.  
4. **Ignore anomalies**:  
   - If AD is removed (as in step 3 of the trajectory), assume it is an exception or error, not part of the inspection pair logic.  

## Cautions
- **Assume the edit always targets the inspection pair** (BE).  
- **Ignore conflicting actions** (e.g., removing AD) that may occur due to unresolved cases.  
- **Current observations override the skill** if the environment reveals inconsistent behavior.  

Current observations and environment feedback always override this skill.