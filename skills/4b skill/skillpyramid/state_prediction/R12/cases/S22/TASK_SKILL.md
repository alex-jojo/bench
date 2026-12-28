# Predict Track Map After Pressing K3

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict the track map after pressing K3, focusing on the inspection pair BE and its pre-press relationship.

## Possible Strategies
1. Analyze the current track map to determine the pre-press relationship of BE (direct/indirect/disconnected).  
2. Apply the rule for K3 based on this relationship:  
   - If **direct** (BE exists), remove the track BE.  
   - If **indirect** (no direct track but connected via others), add a track that indirectly connects BE.  
   - If **disconnected** (no route between B and E), add a track to connect them.  

## Retrieved Lessons
- **state-prediction-r12-h10**: K3 adds BD when BE is indirectly connected.  
- **state-prediction-r12-h01**: Direct relationships trigger removal of the track.  
- **state-prediction-r12-h16**: Edits must follow relationship-based logic (direct → remove, indirect → add).  

## Execution Checklist
1. **Current Tracks**: AB, AE, BC, BD, BE, CE, DE.  
2. **Inspect BE**: Track BE exists → **direct** relationship.  
3. **Apply K3 Rule**: Remove BE (direct → remove).  
4. **Modified Tracks**: AB, AE, BC, BD, CE, DE.  

## Cautions
- Ensure the edit targets only the inspection pair's track (BE).  
- Verify the relationship classification before applying the edit.  
- Cross-check with retrieved rules to avoid ambiguous actions (e.g., adding unrelated tracks).  

Current observations and environment feedback always override this skill.