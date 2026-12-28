# Predict Track Edit After Pressing K3

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Determine the track map after pressing K3 by analyzing the pre-press relationship of the inspection pair BE and applying the corresponding edit (add/remove).

## Possible Strategies
1. **Check Pre-Press Relationship**: Determine if BE is directly connected, indirectly connected, or disconnected.
2. **Apply Edit Based on Relationship**: 
   - **Direct**: Remove the track between BE.
   - **Indirect**: Add a track to connect BE via other stations.
   - **Disconnected**: Add the direct track between BE.

## Retrieved Lessons
- **K3 (BE)**: When the inspection pair is **direct** (BE is present), the edit is to **remove BE** (as per rule consistency).
- **Current Tracks**: BE is already present in the initial state, confirming a **direct** relationship.

## Execution Checklist
1. **Check if BE is present**: Yes, BE is in the initial tracks.
2. **Determine relationship**: BE is directly connected (direct).
3. **Apply edit**: Remove BE.
4. **Update track map**: Remove BE from the current tracks.

## Cautions
- Ensure the current track state is accurately assessed before applying edits.
- The same button and relationship always select the same edit, so verify consistency in the environment.
- If the environment feedback changes, adjust the strategy accordingly.

Current observations and environment feedback always override this skill.