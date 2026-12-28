# Predict Track Edit for K3 (BE)

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict the track map after pressing K3 (BE) based on the pre-press relationship classification of the inspection pair.

## Possible Strategies
1. Classify the pre-press relationship of stations B and E.  
2. Determine the edit action (add/remove track) for K3 based on the relationship.  
3. Apply the edit to the initial empty track map.  

## Retrieved Lessons
- **Relationship Classification**: When stations are disconnected (no direct/indirect track), the edit is to add a track between them.  
- **K3 Rule**: The same button and relationship always select the same edit. For BE, if disconnected, add BE.  

## Execution Checklist
- **Step 1**: Check if B and E are connected. Since the initial track map is empty, they are disconnected.  
- **Step 2**: Apply the edit for K3: Add track BE.  
- **Step 3**: Confirm the post-press track map includes BE.  

## Cautions
- Ensure the edit strictly follows the inspection pair's stations as per the problem's rules.  
- Discrepancies in example trajectories (e.g., adding CE instead of BE) may indicate untested cases, but the problem states the same button and relationship always select the same edit.  

Current observations and environment feedback always override this skill.