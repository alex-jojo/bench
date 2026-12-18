# Button Toggle Track with Relationship Classification  

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.  

## Purpose  
Toggle the track corresponding to a button's inspection pair (AB, CD, BE) and determine the pre-press relationship (direct, indirect, disconnected) based on track existence and connectivity.  

## Possible Strategies  
1. **Check Track Presence:** Verify if the inspection pair's track (CD for K2) exists in the current map.  
2. **Classify Pre-Press Relationship:**  
   - **Direct:** Track exists (CD is present).  
   - **Indirect/Disconnected:** Track absent, check connectivity through other tracks.  
3. **Apply Toggle Operation:** Remove CD if present (as K2's action requires).  
4. **Update Track Map:** List all tracks except CD after removal.  

## Retrieved Lessons  
- **button-toggle-track-relationship-classifier:** Use inspection pair to determine target track, classify relationship type, and apply toggle operation.  
- **Key Assumption:** The button's action always toggles the inspection pair's track.  

## Execution Checklist  
- **Pre-Press Check:** Confirm CD is present in current tracks (`before` includes CD).  
- **Relationship Classification:** CD has a direct track (present).  
- **Toggle Action:** Remove CD (as K2's action requires).  
- **Post-Press Map:** Tracks become AB, AC, AD, AE, BD, CE.  

## Cautions  
- Assumes the button's rule is to toggle the inspection pair's track.  
- No observed examples of disconnected states in trajectories.  
- Current observations and environment feedback always override this skill.  

Current observations and environment feedback always override this skill.