# Predict Track Map After K1 Press

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict the track map after pressing K1, focusing on the inspection pair AB and applying the correct edit based on the pre-press relationship.

## Possible Strategies
1. Analyze the current track map to determine the pre-press relationship of AB (direct, indirect, or disconnected).  
2. Apply the corresponding edit for K1:  
   - If AB is **direct** (track exists), remove AB.  
   - If AB is **disconnected** (no track exists), add AB.  
3. Generate the post-press track map by applying the edit.

## Retrieved Lessons
- **K1 (AB):** Toggles the presence of AB. If AB exists, it is removed; if absent, it is added.  
- **Consistency Rule:** The same button and relationship always select the same edit, though some trajectories show anomalies (e.g., K1 affecting unrelated tracks).  
- **Current Tracks:** AB, AD, AE, BC, BD, BE, CE.  

## Execution Checklist
- **Step 1:** Check if AB exists in the current track list.  
- **Step 2:** If AB exists (direct relationship), remove AB.  
- **Step 3:** If AB does not exist (disconnected), add AB.  
- **Step 4:** Output the resulting track map.  

## Cautions
- The rule "same button and relationship always select the same edit" may conflict with observed anomalies (e.g., K1 removing AC instead of AB).  
- Current tracks include AB, so the pre-press relationship is **direct**.  
- The edit for K1 is to **remove AB**.  

Current observations and environment feedback always override this skill.