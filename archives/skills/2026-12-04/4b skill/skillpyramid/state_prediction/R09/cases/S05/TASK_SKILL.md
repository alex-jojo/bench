# Predict Track Map After K3 Press

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict the track map after pressing K3, considering the current state of tracks and the classification of the BE pair.

## Possible Strategies
1. **Check Current State**: Inspect whether the BE track exists in the current track list.  
2. **Toggle Track**: Press K3 to add or remove the BE track based on its current presence.  
3. **Verify Connectivity**: Confirm the updated connectivity classification for BE after the toggle.

## Retrieved Lessons
- **Toggle Logic**: Pressing K3 toggles the presence of the BE track (state-prediction-r09-h12).  
- **Classification Rules**: Before pressing, BE is classified as "disconnected" (no direct track, no indirect path) (state-prediction-r09-h08).  
- **State-Dependent Effects**: The button press effect depends on the current track state (state-prediction-r09-h11).

## Execution Checklist
1. **Inspect Current Tracks**:  
   - Current tracks: AB, AC, AD, AE, BC, CE, DE.  
   - BE is **not present** (disconnected).  

2. **Toggle BE Track**:  
   - Press K3 to **add BE** (since it is absent).  

3. **Confirm Updated Map**:  
   - Final tracks should include BE.  
   - Verify that BE is now **directly connected** (classification: direct).  

## Cautions
- The effect of pressing K3 depends on the current presence of BE. Ensure the action is applied only once.  
- Other tracks (e.g., AE, BC) may be affected in unrelated steps, but the primary focus is on BE.  
- Always verify the final track list against the goal (AB, AC, AD, AE, BC, CE, DE, BE) to ensure correctness.  

Current observations and environment feedback always override this skill.