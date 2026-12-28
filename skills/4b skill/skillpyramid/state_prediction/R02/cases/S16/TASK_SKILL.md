# Predict Track Edit for K1

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict the track map after pressing K1 by determining the pre-press relationship of the inspection pair AB and applying the corresponding edit.

## Possible Strategies
1. **Identify the pre-press relationship** of the inspection pair AB (direct, indirect, or disconnected).  
2. **Determine the edit action** (add or remove) based on the relationship and the rule table.  
3. **Apply the edit** to the current track map.  

## Retrieved Lessons
- **K1 (AB)**: If the relationship is **disconnected**, add AB. If **direct**, remove AB (as per state-prediction-r02-h15).  
- **Consistency**: The same button and relationship always select the same edit.  

## Execution Checklist
- **Current Tracks**: AB, AD, AE, BC, BD, BE, CE.  
- **Inspection Pair**: AB.  
- **Pre-Press Relationship**: Direct (AB is present).  
- **Edit Action**: Remove AB (since relationship is direct).  
- **Post-Press Tracks**: AD, AE, BC, BD, BE, CE.  

## Cautions
- The same button and relationship always select the same edit.  
- Ensure the current track state matches the pre-press conditions.  
- Current observations and environment feedback always override this skill.