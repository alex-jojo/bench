# Predict Track Map After K2 Press

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict the track map after pressing K2 (CD) based on the pre-press relationship of the inspection pair and the rule that disconnected pairs trigger track additions.

## Possible Strategies
1. Classify the pre-press relationship of the inspection pair CD (direct, indirect, or disconnected).  
2. Apply the corresponding edit (add/remove track) based on the classification.  
3. Update the track map accordingly.  

## Retrieved Lessons
- **K2 (CD)**: If the relationship is **direct** (CD present), pressing K2 removes the track CD. If **disconnected**, it adds a track to connect them (e.g., BC).  
- **Initial Track State**: CD is present (direct relationship).  

## Execution Checklist
- **Step 1**: Check if CD is present in the current tracks.  
- **Step 2**: If CD is present (direct relationship), remove the track CD.  
- **Step 3**: Update the track map by removing CD.  

## Cautions
- Ensure the retrieved skill's logic aligns with the current track state.  
- If CD is present, the relationship is direct, and pressing K2 removes it.  
- The same button and relationship always select the same edit.  

Current observations and environment feedback always override this skill.