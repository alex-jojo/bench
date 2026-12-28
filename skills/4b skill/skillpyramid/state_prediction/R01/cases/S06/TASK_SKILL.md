# Predict Track Map After Pressing K2

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict the track map after pressing K2 (CD) based on the pre-press relationship of CD and the rule that disconnected pairs trigger track additions.

## Possible Strategies
1. Analyze the current track map to determine the relationship between C and D.  
2. Apply the rule: if CD is disconnected, pressing K2 adds a track to connect them (e.g., BC).  
3. Update the track map with the new track and verify connectivity.

## Retrieved Lessons
- **state-prediction-r01-h04**: K2 (CD) is classified as disconnected before the press. Pressing K2 adds a track (e.g., BC) to connect C to B, which is already connected to D via BD.  
- **state-prediction-r01-h14**: K2 (CD) removes the direct track between C and D if it is present. Since CD is not present initially, the edit adds a track to connect them.  
- **state-prediction-r01-h11**: The same button and relationship always select the same edit. For K2 (CD), the edit is to add a track connecting the pair through an intermediate station (B in this case).

## Execution Checklist
- **Check current tracks**: CD is not present in the initial map (AB, AC, AE, BD, CE, DE).  
- **Classify CD's relationship**: C is connected to A and E (AC, AE), while D is connected only to B (BD). No direct or indirect path exists between C and D → **disconnected**.  
- **Apply the rule**: Pressing K2 adds a track between C and B (BC) to connect the pair through B.  
- **Update the track map**: Add BC to the existing tracks.  

## Cautions
- Ensure the classification of CD as disconnected is applied, even if there appears to be an indirect path (e.g., C-E-D). In this case, there is no such path.  
- The same button and relationship always select the same edit, so the action for K2 (CD) is to add BC, not CD.  
- Current observations and environment feedback always override this skill.