# Predict Track Map After Pressing K2

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict the track map after pressing K2 by determining the pre-press relationship of CD and applying the corresponding edit.

## Possible Strategies
1. **Identify the pre-press relationship** of the inspection pair CD (direct, indirect, or disconnected).  
2. **Apply the edit for K2** based on the relationship:  
   - If **direct** (track CD exists), remove CD.  
   - If **disconnected** (track CD does not exist), add CD.  
3. **Generate the final track map** by applying the edit to the initial state.

## Retrieved Lessons
- **K2 (CD)**: When the relationship is **direct**, the edit is to **remove CD** (as per state-prediction-r04-h13).  
- **CD is present in the initial state**, so the relationship is **direct**.  
- **Rule consistency**: The same button and relationship always select the same edit.  

## Execution Checklist
1. **Check the initial track map**: Confirm CD is present (direct relationship).  
2. **Apply the edit**: Remove CD.  
3. **Verify the final track map**: Ensure CD is no longer in the list.  

## Cautions
- The same button and relationship always select the same edit.  
- Current tracks must be checked before applying the edit.  
- If the track is absent (disconnected), the edit is to add CD.  
- The final track map must exclude CD after the edit.  

Current observations and environment feedback always override this skill.