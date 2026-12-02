# Predict Track Map After K2 Press

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict the track map after pressing K2 (CD) based on the inspection_pairs and current track state. Determine if CD is added or removed, and verify the resulting connectivity.

## Possible Strategies
1. Check if CD is present in the initial tracks.  
2. Apply K2's effect (add/remove CD) based on its current state.  
3. Verify the resulting track map and connectivity classification.  

## Retrieved Lessons
- **Button Toggle Rule**: Pressing K2 (CD) toggles the presence of the CD track. If CD is absent, it is added; if present, it is removed.  
- **State-Dependent Classification**: The classification of CD (direct/indirect/disconnected) depends on the track map before the press.  
- **Consistent Button Behavior**: The same button (K2) always modifies the track between its inspection pair (CD), regardless of current state.  

## Execution Checklist
1. **Check CD's Initial Presence**: Confirm CD is not in the current tracks (AB, AC, AD, BC, BD, CE, DE).  
2. **Apply K2 Press**: Add CD to the track map (since it is absent).  
3. **Verify Resulting Tracks**: Ensure CD is present and reclassify the pair as "direct" (now connected by a direct track).  
4. **Confirm Connectivity**: Verify that CD is directly connected (no intermediate stations) after the press.  

## Cautions
- **Button Effects**: While K2 primarily affects CD, some trajectories show secondary effects (e.g., removing AD). However, the primary rule is to toggle CD.  
- **State Dependency**: The classification of CD before the press is "indirect" (connected via AC/AD/BC/BD). After adding CD, it becomes "direct".  
- **Track Conflicts**: If other tracks are modified (e.g., AD), ensure they align with the button's intended effect.  

Current observations and environment feedback always override this skill.