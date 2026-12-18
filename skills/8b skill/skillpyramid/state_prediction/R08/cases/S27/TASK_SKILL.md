# Button Track Toggle and Relationship Classification

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Classifies the pre-press relationship between inspection pair stations and toggles the corresponding track based on its presence.

## Possible Strategies
1. **Identify Inspection Pair**: Confirm the station pair (AB, CD, or BE) assigned to the button (K1, K2, or K3).  
2. **Check Track Presence**:  
   - If the inspection pair's track exists → **Direct** relationship.  
   - If absent, check for alternative routes:  
     - If alternative routes exist → **Indirect** relationship.  
     - If no routes exist → **Disconnected** relationship.  
3. **Apply Toggle Rule**:  
   - If track exists → remove it (transition to indirect/disconnected).  
   - If track does not exist → add it (transition to direct).  
4. **Update Map State**: Modify the track's presence and reclassify relationships for affected pairs.  

## Retrieved Lessons
- **button-track-toggle-classification**: The inspection pair's track is toggled (added/removed) based on its pre-press state. Relationships are classified strictly by the inspection pair's track state, not other tracks.  

## Execution Checklist
- **Verify Current Track State**: Confirm AB is present in the initial observation.  
- **Classify Pre-Press Relationship**: Since AB exists, classify as **direct**.  
- **Apply Toggle**: Remove AB (as K1 toggles AB).  
- **Update Track Map**: Post-press tracks = [AC, AD, AE, BC, BD, BE, CD].  

## Cautions
- Ensure no unintended edits to non-inspection-pair tracks (e.g., CD or BE).  
- The same button press always toggles the same inspection pair's track.  
- Pre-press classification depends solely on the inspection pair's track state, not other connections.  

Current observations and environment feedback always override this skill.