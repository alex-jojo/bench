# Button Track Toggle and Relationship Classification

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Classifies the pre-press relationship between inspection pair stations and toggles the corresponding track based on its presence.

## Possible Strategies
1. **Identify Inspection Pair**: K3 is assigned to station pair BE.  
2. **Check Track Presence**:  
   - Current tracks: AC, AD, AE, BD, CE, DE.  
   - BE track is **absent**.  
3. **Determine Pre-Press Relationship**:  
   - No direct BE track.  
   - Indirect route exists via BD-DE.  
   - **Classification**: *Indirect*.  
4. **Apply Toggle Rule**:  
   - Add BE track (since it is absent).  
5. **Predict Post-Press Map**:  
   - New tracks: AC, AD, AE, BD, CE, DE, **BE**.  

## Retrieved Lessons
- **button-track-toggle-classification** ensures toggling only affects the inspection pair's track (BE).  
- Pre-press classification depends solely on the inspection pair's track state and connectivity.  

## Execution Checklist
- **Verify**: BE track is absent in initial state.  
- **Confirm**: Indirect route exists via BD-DE.  
- **Apply**: Add BE track (toggle operation).  
- **Output**: Updated map includes BE; pre-press relationship is *indirect*.  

## Cautions
- No unintended edits to non-BE tracks (e.g., AC, AD).  
- Assumes consistent button behavior across states.  
- Prioritize indirect route verification before toggling.  

Current observations and environment feedback always override this skill.