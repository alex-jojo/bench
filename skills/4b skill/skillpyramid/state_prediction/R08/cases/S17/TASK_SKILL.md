# Predict Track Map for K1

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict the track map after pressing K1 (inspection pair AB) by analyzing the pre-press relationship and applying the corresponding track edit.

## Possible Strategies
1. Analyze the pre-press relationship of AB (direct/indirect/disconnected).  
2. Apply the edit (add/remove) based on the relationship.  
3. Generate the final track map after the edit.  

## Retrieved Lessons
- **state-prediction-r08-h02**: Use inspection pair relationships to determine edits.  
- **state-prediction-r08-h06**: Apply track edits via relationship-analyzer for direct/indirect/disconnected rules.  
- **state-prediction-r08-h20**: Direct relationships trigger track removal.  

## Execution Checklist
- **Current tracks**: AB, AC, AD, AE, BC, BD, BE, CE.  
- **Inspection pair**: AB (K1).  
- **Pre-press relationship**: Direct (AB exists).  
- **Edit action**: Remove AB (direct relationship).  
- **Post-press tracks**: AC, AD, AE, BC, BD, BE, CE.  

## Cautions
- The same button (K1) and relationship (direct) always trigger the same edit (remove AB).  
- Ensure the edit targets the correct track (AB) and respects the current state.  
- No other tracks are modified unless explicitly required by inspection pair rules.  

Current observations and environment feedback always override this skill.