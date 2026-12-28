# Predict Track Map After K3 Press

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict the track map after pressing K3, focusing on the inspection pair BE and its pre-press relationship.

## Possible Strategies
1. Analyze the current track state for the inspection pair BE.  
2. Classify BE's relationship as direct, indirect, or disconnected.  
3. Apply the edit (add/remove) based on the retrieved skill's logic for K3.  

## Retrieved Lessons
- **K3 (BE)**: If BE is present (direct), remove it. If BE is absent (disconnected), add it.  
- **Relationship Classification**: Direct (track exists), indirect (connected via other stations), disconnected (no route).  

## Execution Checklist
- **Current Tracks**: AB, AE, BC, BD, BE, CE, DE.  
- **Inspection Pair**: BE (present in current tracks).  
- **Relationship**: Direct (BE exists).  
- **Edit**: Remove BE.  
- **Post-Press Tracks**: AB, AE, BC, BD, CE, DE.  

## Cautions
- Ensure the edit strictly follows the inspection pair's relationship.  
- Conflicts with trajectory steps (e.g., step 3 adds BE) may indicate edge cases or errors in the provided data.  
- Current observations always override the skill.