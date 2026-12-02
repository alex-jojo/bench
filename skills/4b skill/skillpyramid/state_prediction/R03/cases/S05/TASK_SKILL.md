# Predict Track Map After K3 Press

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict the track map after pressing K3, classify the BE pair's relationship before the press, and ensure the final state aligns with the goal.

## Possible Strategies
1. **Identify current state of BE**: Check if BE is present in the initial tracks.  
2. **Apply K3 press**: Toggle BE's presence based on its current state.  
3. **Classify BE's relationship**: Determine if BE is direct, indirect, or disconnected before the press.  
4. **Validate final state**: Confirm the updated track map matches the goal (AB, DE) after the press.

## Retrieved Lessons
- **Button toggle logic**: Pressing K3 (BE) toggles the presence of BE. If BE is not present, it is added.  
- **Indirect connection**: BE is indirectly connected via A or C (B-A-E or B-C-E) before the press.  
- **Goal alignment**: The final state must include AB and DE, with BE added after the press.

## Execution Checklist
1. **Check BE's current state**:  
   - Initial tracks: AB, AC, AD, AE, BC, CE, DE.  
   - BE is **not present** (disconnected).  

2. **Classify BE before press**:  
   - **Indirect**: B and E are connected via A (B-A-E) or C (B-C-E).  

3. **Apply K3 press**:  
   - Toggle BE's presence. Since BE is not present, it is **added**.  

4. **Update track map**:  
   - Final tracks: AB, AC, AD, AE, BC, CE, DE, BE.  

5. **Verify goal alignment**:  
   - Ensure AB and DE are present (they are).  
   - Confirm BE is added (it is).  

## Cautions
- **Button consistency**: The same button (K3) always affects its inspection pair (BE), regardless of the map's state.  
- **Indirect connections**: BE is indirectly connected before the press, so its classification is indirect.  
- **Goal validation**: The final state must include AB and DE, with BE added as per the press.  

Current observations and environment feedback always override this skill.