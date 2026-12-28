# Predict Track Edit for K1

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict the track map after pressing K1 by determining the pre-press relationship of the inspection pair AB and applying the corresponding edit.

## Possible Strategies
1. Analyze the initial track connections for AB.  
2. Classify AB's relationship as direct, indirect, or disconnected.  
3. Apply the edit based on the classification:  
   - **Direct**: Remove the track AB.  
   - **Indirect**: Add the direct track AB.  
   - **Disconnected**: Add a track connecting A or B to another station.  

## Retrieved Lessons
- **Indirect Relationship**: Add the direct track (e.g., AB) if stations are connected via intermediaries.  
- **Direct Relationship**: Remove the track (e.g., AB) if it exists.  
- **Disconnected Relationship**: Add a track to connect the stations (e.g., AC for A-B).  

## Execution Checklist
- **Step 1**: Check if AB exists in the initial tracks.  
  - Initial tracks: AC, AD, AE, BC, BD, CD, DE → AB is **not present**.  
- **Step 2**: Determine the relationship:  
  - A is connected to C, D, E.  
  - B is connected to C, D.  
  - A and B are connected via C or D → **Indirect**.  
- **Step 3**: Apply the edit for indirect relationship → **Add AB**.  

## Cautions
- Conflicting rules may exist; prioritize environment feedback over retrieved skill specifics.  
- The same button and relationship always select the same edit, but trajectory inconsistencies (e.g., adding CE instead of AB) may require further validation.  

Current observations and environment feedback always override this skill.