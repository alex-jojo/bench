# Predict Track Map After Pressing K1

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict the track map after pressing K1 by determining the pre-press relationship of the inspection pair AB and applying the corresponding edit.

## Possible Strategies
1. **Identify the pre-press relationship** of the inspection pair AB.  
2. **Apply the edit** based on the relationship:  
   - If **direct** (track exists), remove the track AB.  
   - If **indirect** (no direct track but connected via others), add a connecting track.  
   - If **disconnected** (no route exists), add a direct track.  
3. **Generate the final track map** by applying the edit to the initial state.

## Retrieved Lessons
- **Direct Relationship (AB):** Remove the track AB.  
- **Indirect Relationship (BE):** Add the direct track BE.  
- **Disconnected Relationship (CD):** Add the direct track CD.  

## Execution Checklist
- **Step 1:** Check if AB is present in the initial track map.  
  - **AB is present**, so the relationship is **direct**.  
- **Step 2:** Apply the edit to remove AB.  
- **Step 3:** Generate the final track map by removing AB from the initial state.  

## Cautions
- Ensure the edit aligns with the inspection pair's pre-press relationship.  
- Verify that the same button and relationship always select the same edit.  
- The trajectory may show inconsistencies, but the rules must be applied strictly based on the pre-press state.  

Current observations and environment feedback always override this skill.