# Predict Track Map After Pressing K2

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict the track map after pressing K2, focusing on the inspection pair CD and its pre-press relationship.

## Possible Strategies
1. Assess the pre-press relationship between stations C and D.  
2. Apply the K2 edit based on the retrieved skill logic: if disconnected, add CD.  
3. Verify the post-press track map by applying the edit to the initial state.

## Retrieved Lessons
- **K2 (CD)**: When the pair is disconnected (no direct track), the edit is to **add CD** (per state-prediction-r04-h13 and state-prediction-r04-h18).  
- **Relationship classification**: CD is disconnected in the initial state (no direct track).  
- **Trajectory alignment**: The edit for K2 in the initial state (CD absent) is to add CD, resolving the disconnected relationship.

## Execution Checklist
- **Step 1**: Check if CD is present in the initial tracks.  
  - Current tracks: AB, AC, AD, BC, BD, CE, DE → CD is **not present**.  
- **Step 2**: Confirm the pre-press relationship between C and D is **disconnected**.  
- **Step 3**: Apply the K2 edit: **add CD**.  
- **Step 4**: Generate the post-press track map by including CD in the initial tracks.

## Cautions
- Ensure trajectory-based edits align with current track state.  
- Verify indirect connections through intermediate stations only if explicitly required.  
- The same button and relationship always select the same edit (add CD for disconnected CD).  

Current observations and environment feedback always override this skill.