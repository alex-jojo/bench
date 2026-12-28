# Predict Track Map After Pressing K3

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict the track map after pressing K3 based on the pre-press relationship of the inspection pair BE and the rules for button edits.

## Possible Strategies
1. **Identify the pre-press relationship of BE** (direct/indirect/disconnected).  
2. **Apply the edit for K3** based on the relationship (add/remove the track between BE).  
3. **Generate the final track map** by applying the edit to the initial state.

## Retrieved Lessons
- **K3 (BE)**: When the inspection pair is **disconnected**, the edit is to **add BE**. When **direct**, the edit is to **remove BE** (per retrieved skill rules).  
- **Consistency**: The same button and relationship always select the same edit.  

## Execution Checklist
- **Step 1**: Check if BE is present in the initial tracks.  
  - **Initial tracks**: AB, AC, AE, BC, BD, BE, CD → BE is **present**.  
- **Step 2**: Classify the relationship of BE.  
  - **BE is present** → **direct** relationship.  
- **Step 3**: Apply the edit for K3.  
  - **Direct → remove BE**.  
- **Step 4**: Generate the final track map by removing BE from the initial state.  

## Cautions
- **Conflicting Rules**: Retrieved skills may suggest BE is disconnected, but the initial observation shows BE is present. Prioritize the initial observation over conflicting rules.  
- **Environment Feedback**: Current observations always override the skill. If BE is not present, the edit is to add it.  

Current observations and environment feedback always override this skill.