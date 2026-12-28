# Predict Track Map After K1 Press

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict the track map after pressing K1 by analyzing the pre-press relationship of the inspection pair AB and applying the corresponding track edit.

## Possible Strategies
1. Classify the pre-press relationship of AB (direct/indirect/disconnected).  
2. Apply the rule for K1 based on the relationship:  
   - If direct, remove the track AB.  
   - If indirect, add a track that connects AB indirectly.  
   - If disconnected, connect AB via another station.  
3. Update the track map state with the applied edit.

## Retrieved Lessons
- **state-prediction-r12-h16**: Track edits are determined by the pre-press relationship of the inspection pair.  
- **state-prediction-r12-h10**: K1 removes AB if it is direct (as AB is present in the initial state).  
- **state-prediction-r12-h01**: Edits must follow strict relationship-based logic (direct → remove, indirect → add).

## Execution Checklist
- **Step 1**: Check if AB is present in the current tracks.  
  - Current tracks: AB, AD, AE, BC, BD, BE, CE → AB is present (direct relationship).  
- **Step 2**: Apply K1's rule for direct relationship: remove AB.  
- **Step 3**: Update the track map by removing AB.  
- **Step 4**: Verify the final tracks: AD, AE, BC, BD, BE, CE.

## Cautions
- The same button and relationship always select the same edit.  
- Environment feedback may override assumptions.  
- Ensure the edit targets the correct track (AB in this case).  
- Cross-verify with retrieved rules to avoid inconsistent edits.  

Current observations and environment feedback always override this skill.