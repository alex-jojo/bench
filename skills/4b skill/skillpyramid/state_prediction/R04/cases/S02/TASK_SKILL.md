# Predict Track Map After Pressing K2

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict the track map after pressing K2 by analyzing the pre-press relationship of the inspection pair CD and applying the correct edit.

## Possible Strategies
1. **Identify the pre-press relationship** of the inspection pair CD (direct/indirect/disconnected).  
2. **Apply the edit** for K2 based on the relationship:  
   - If **direct** (CD exists), remove the track CD.  
   - If **disconnected** (CD absent), add the track CD.  

## Retrieved Lessons
- **K2 (CD)**: When the pair is **direct** (track exists), the edit is to **remove CD** (state-prediction-r04-h13).  
- **K2 (CD)**: If the track is absent, the action has no effect (state-prediction-r04-h13).  
- **K2 (CD)**: The edit is strictly tied to the presence/absence of the track between C and D.  

## Execution Checklist
1. **Check the pre-press state**: CD is present in the initial tracks (AB, AC, AD, BD, BE, CD, CE).  
2. **Classify the relationship**: CD is **direct** (track exists).  
3. **Apply the edit**: Remove the track CD.  
4. **Verify the final map**: Exclude CD from the tracks.  

## Cautions
- Ensure the relationship is correctly classified before applying the edit.  
- Cross-verify with retrieved skill rules for consistency.  
- The edit for K2 is strictly tied to the presence/absence of the track between C and D, not other tracks.  

Current observations and environment feedback always override this skill.