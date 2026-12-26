# Predict Track Map After Button Press

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict the track map after pressing K2, inspecting station pair CD, given the current tracks: AB, AC, BC, BD, CE, DE.

## Possible Strategies
1. Identify the inspection pair for K2 (CD).  
2. Check if the track between C and D exists in the current map.  
3. Toggle the track's presence (add if absent, remove if present).  
4. Compile the updated track map.  

## Retrieved Lessons
- **Toggle Rule**: Pressing K2 (CD) adds/removes the track between C and D (state-prediction-r04-h15).  
- **State Dependency**: Button effects depend on the current track state (state-prediction-r04-h03).  
- **Track Consistency**: Only the inspection pair's track is modified; others remain unchanged (state-prediction-r04-h19).  

## Execution Checklist
1. **Current State Check**: CD is not in the initial tracks (AB, AC, BC, BD, CE, DE).  
2. **Action**: Press K2 (CD) to add the track.  
3. **Result**: CD is added to the track map.  
4. **Final Tracks**: AB, AC, BC, BD, CE, DE, CD.  

## Cautions
- Button effects may vary based on the current track configuration.  
- Verify the pair's connectivity before toggling.  
- Unintended side effects (e.g., adding tracks not in the pair) may occur in inconsistent states (state-prediction-r04-h11).  

Current observations and environment feedback always override this skill.