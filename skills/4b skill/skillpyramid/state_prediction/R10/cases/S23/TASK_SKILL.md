# Predict Track Edit for K1 (AB)

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict the track map after pressing K1 (AB) by determining the pre-press relationship of the inspection pair and applying the consistent edit rule.

## Possible Strategies
1. **Analyze the pre-press relationship** of the inspection pair (AB) to determine if it is direct, indirect, or disconnected.  
2. **Apply the consistent edit** for K1 based on the relationship:  
   - **Direct**: Remove the track AB.  
   - **Indirect**: Add the track AB.  
   - **Disconnected**: Add the track AB.  
3. **Generate the post-press track map** by modifying the initial tracks according to the edit.

## Retrieved Lessons
- **Relationship Classification**: The inspection pair AB is **direct** (present in the initial track map).  
- **Edit Consistency**: K1 (AB) always applies the same edit based on the pre-press relationship.  
- **Button-Relationship Mapping**: Direct relationships trigger removal of the track, while disconnected/indirect relationships trigger addition.

## Execution Checklist
- **Step 1**: Confirm the pre-press relationship of AB.  
  - Initial tracks include AB → **Direct**.  
- **Step 2**: Apply the edit for K1 (AB).  
  - Direct → **Remove AB**.  
- **Step 3**: Generate the post-press track map by removing AB from the initial list.  

## Cautions
- Ensure the edit aligns with the pre-press relationship and button assignment.  
- Verify that the same button always applies the same edit in consistent states.  
- The initial observation explicitly includes AB, so the relationship is direct.  

Current observations and environment feedback always override this skill.