# Track Toggle and Classification

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict the track map after pressing K2 and classify the station pair CD before the press.

## Possible Strategies
1. Identify the inspection pair for K2 (CD).  
2. Check if the track CD exists in the current state.  
3. Toggle the track (remove if present, add if absent).  
4. Classify CD as direct/indirect/disconnected before the toggle.  

## Retrieved Lessons
- **Track Toggle Rule**: Pressing K2 (CD) toggles the presence of the track between C and D.  
- **Connectivity Classification**: Direct if a track exists; indirect if connected via other tracks; disconnected if no path exists.  

## Execution Checklist
- **Current Track State**: CD is present (before: AB, AC, AD, BD, BE, CD, DE).  
- **Toggle Action**: Remove CD (since it is present).  
- **Post-Press Tracks**: AB, AC, AD, BD, BE, DE.  
- **Pre-Press Classification**: CD is **direct** (direct track exists).  

## Cautions
- The same button (K2) always toggles the track for CD.  
- Current track state determines whether the action adds or removes a track.  
- Verify that the classification matches the pre-press track state.  

Current observations and environment feedback always override this skill.