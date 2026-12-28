# Predict Track Map for K3 (BE)

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict the track map after pressing K3 (BE) by analyzing the pre-press relationship of the inspection pair BE and applying the corresponding track edit.

## Possible Strategies
1. Classify the pre-press relationship of BE as indirect (no direct track but connected via B-D-E).  
2. Apply the edit to add the direct track BE, as the inspection pair requires a direct connection.  
3. Update the track map by adding BE to the existing tracks (AB, AD, BC, BD, CE, DE).

## Retrieved Lessons
- **state-prediction-r08-h09**: Analyze pre-press relationships for K3 (BE) and determine whether to add or remove the track.  
- **state-prediction-r08-h02**: Apply track edit logic based on inspection pair relationships (direct/indirect).  
- **state-prediction-r08-h20**: Classify BE as indirectly connected (via B-D-E) and add the direct track BE.

## Execution Checklist
1. **Classify BE's pre-press relationship**:  
   - Check existing tracks: AB, AD, BC, BD, CE, DE.  
   - BE is not directly connected (no BE track).  
   - B is connected to D, and D is connected to E → BE is indirectly connected.  

2. **Determine the edit for K3**:  
   - Since BE is indirectly connected, the edit is to **add** the direct track BE.  

3. **Apply the edit**:  
   - Add BE to the track map.  

4. **Verify the updated track map**:  
   - Confirm the new track map includes all original tracks (AB, AD, BC, BD, CE, DE) plus the added track BE.  

## Cautions
- The same button (K3) and relationship (BE) always select the same edit (add BE in this case).  
- Environment feedback may override assumptions about track existence or edit outcomes.  
- Ensure the action budget is respected when applying edits.  
- Only apply the edit to the inspection pair BE; other tracks remain unchanged.  

Current observations and environment feedback always override this skill.