# Track Prediction for K1 Press

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict the track map after pressing K1 (AB pair) and classify the connectivity of stations A and B before the press.

## Possible Strategies
1. **Identify current track state**: Check if AB is present in the initial track map.  
2. **Apply K1 press**: Toggle the AB track (add if absent, remove if present).  
3. **Classify pre-press connectivity**: Determine if AB is direct, indirect, or disconnected based on existing tracks.  
4. **Verify post-press state**: Confirm the updated track map and reclassify AB after the toggle.  

## Retrieved Lessons
- **track-toggle-by-inspection-pair**: K1 (AB) toggles the track between A and B. If absent, it is added; if present, it is removed.  
- **state-prediction-r11-h07**: Before pressing K1, AB is classified as **indirect** due to paths via A-C-B or A-D-B.  

## Execution Checklist
1. **Current Track Check**:  
   - Initial tracks: AC, AD, AE, BC, BD, CD, DE.  
   - AB is **not present** (absent).  
2. **Apply K1 Press**:  
   - Toggle AB: Add AB to the track map.  
3. **Pre-Press Classification**:  
   - Stations A and B are **indirectly connected** via A-C-B or A-D-B.  
4. **Post-Press Verification**:  
   - Confirm AB is added to the track map.  
   - Reclassify AB as **direct** after the toggle.  

## Cautions
- **Same Button Consistency**: K1 always toggles AB, not other tracks (e.g., AE or CE).  
- **State-Dependent Effects**: If AB is absent, pressing K1 adds it; if present, it removes it.  
- **Unresolved Ambiguities**: If K1’s effect deviates (e.g., adding AE instead of AB), re-evaluate the inspection pair mapping.  
- **Goal Alignment**: Ensure the final track map includes AB to achieve the goal state.  

Current observations and environment feedback always override this skill.