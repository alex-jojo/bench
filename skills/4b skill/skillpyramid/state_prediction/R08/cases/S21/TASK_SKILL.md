# Predict Track Map After Button Press

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict the track map after pressing a button by analyzing the station pair's current connectivity and applying the button's effect (add/remove) to the track map.

## Possible Strategies
1. Identify the station pair for the button press (e.g., K1: AB).  
2. Check if a direct track exists between the pair before the press.  
3. Apply the button press to toggle the track (add if absent, remove if present).  
4. Verify the resulting track map against the environment's feedback.

## Retrieved Lessons
- **Button Action Consistency**: Pressing a button toggles the track between its assigned stations (e.g., K1: AB, K2: CD, K3: BE).  
- **State-Dependent Classification**: The classification of a button's pair (direct, indirect, disconnected) depends on the map's state before the press.  
- **Toggle Rule**: If the track is present, the button removes it; if absent, it adds it.  

## Execution Checklist
1. **Identify Pair**: Confirm the station pair for the button (e.g., K1: AB).  
2. **Check Current State**:  
   - If the track between the pair is present (e.g., AB is in the initial tracks), the button press removes it.  
   - If the track is absent, the button press adds it.  
3. **Apply Button Press**: Modify the track map by removing or adding the track between the pair.  
4. **Verify Result**: Ensure the resulting track map matches the environment's response.  

## Cautions
- Button effects may vary based on the current track state.  
- Inconsistent steps in the trajectory (e.g., K1 removing AB when it is present) may require re-evaluation.  
- Always verify the final track map against the environment's feedback.  

Current observations and environment feedback always override this skill.