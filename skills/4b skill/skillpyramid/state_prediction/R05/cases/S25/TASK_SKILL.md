# Predict Track Relationship for K3 (BE)

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict the relationship (direct, indirect, or disconnected) between stations BE after pressing K3, given the initial empty track state.

## Possible Strategies
1. Confirm the current connectivity of BE before pressing K3.  
2. Apply the button's edit rule (add/remove track BE).  
3. Classify BE's relationship post-edit based on the updated track map.  

## Retrieved Lessons
- **Button Consistency**: K3 always toggles the track between BE (state-prediction-r05-h12).  
- **Track Toggle Rule**: Pressing K3 adds/removes the direct track between BE (state-prediction-r05-h05).  
- **Initial State Analysis**: With no tracks present, BE is initially disconnected (state-prediction-r05-h12).  

## Execution Checklist
- **State Check**: Confirm BE has no direct track (initial tracks are empty).  
- **Button Action**: Press K3 to add the track BE.  
- **Post-Press Classification**: BE now has a direct track, so classify as "direct".  

## Cautions
- The button's effect depends on the current track state. In an empty map, K3 adds BE.  
- If other tracks exist, the button may alter unrelated tracks (e.g., adding CE in some states), but this is irrelevant here.  
- Always verify the button's edit type (add/remove) via environmental feedback.  

Current observations and environment feedback always override this skill.