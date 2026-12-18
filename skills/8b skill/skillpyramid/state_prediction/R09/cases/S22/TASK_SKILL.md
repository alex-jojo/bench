# Predict Track Map After Button Press

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict the track map state after pressing a button by analyzing inspection pairs and applying consistent edit rules for the button.

## Possible Strategies
1. **Identify Inspection Pair**: Determine the stations assigned to the button (K3 → BE).  
2. **Pre-Press Relationship Check**: Classify the relationship between BE before the press.  
   - **Direct**: Track BE exists (present in current tracks).  
   - **Indirect/Disconnected**: No direct track, but other routes may exist.  
3. **Apply Button Rule**: Use the rule for K3 (BE) to toggle the track.  
   - If BE is **present**, remove it.  
   - If BE is **absent**, add it.  
4. **Predict Post-Press Map**: Update the track list based on the edit.  

## Retrieved Lessons
- **state-prediction-r09-h01**: Confirms BE is a direct track in the initial state (present in current tracks).  
- **state-prediction-r09-h05**: K3's effect depends on the pre-press relationship.  
- **state-prediction-r09-h17**: K3 toggles the BE track (adds if absent, removes if present).  

## Execution Checklist
- **Pre-Press Check**: Confirm BE is **direct** (present in `AB, AE, BC, BD, BE, CE, DE`).  
- **Edit Rule**: Pressing K3 removes BE (since it is present).  
- **Post-Press Map**: Remove BE from the track list; retain all other tracks unchanged.  

## Cautions
- Assumes K3's rule is to remove BE when present. If the rule differs, the result will vary.  
- The pre-press relationship is critical for accurate prediction.  
- No other tracks are modified, so focus only on the inspection pair's track.  
Current observations and environment feedback always override this skill.