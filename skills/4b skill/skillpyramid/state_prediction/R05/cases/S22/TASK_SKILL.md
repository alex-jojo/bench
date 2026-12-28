# Predict Track Map After Pressing K3

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict the track map after pressing K3 (BE pair) based on the pre-press relationship and apply the corresponding track edit.

## Possible Strategies
1. Check if BE is directly connected (track exists).  
2. Classify the relationship (direct/indirect/disconnected).  
3. Apply the edit: remove BE if direct, add a connecting track if indirect, or add BE if disconnected.  

## Retrieved Lessons
- **Direct Relationship**: If BE is directly connected, the edit removes BE.  
- **Indirect Relationship**: If BE is connected via other tracks (e.g., C or D), the edit adds a track to connect them.  
- **Disconnected Relationship**: If BE has no direct or indirect connection, the edit adds BE.  

## Execution Checklist
- **Step 1**: Check if BE exists in the current tracks.  
- **Step 2**: Classify the relationship:  
  - Direct: BE exists → Remove BE.  
  - Indirect: BE connected via C/D → Add a track (e.g., CE or BD).  
  - Disconnected: No connection → Add BE.  
- **Step 3**: Apply the edit and confirm the updated track map.  

## Cautions
- Ensure edits align with the problem's rule that the same button and relationship always select the same edit.  
- Discrepancies in trajectories (e.g., adding CE instead of BE) may indicate untested possibilities, but prioritize the rule-based logic.  

Current observations and environment feedback always override this skill.