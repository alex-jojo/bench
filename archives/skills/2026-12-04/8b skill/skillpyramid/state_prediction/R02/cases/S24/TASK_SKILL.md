# Button Press Track Prediction

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predicts the track map and connectivity classification after a button press using inspection pair toggling logic and pre-press connectivity analysis.

## Possible Strategies
1. Identify the track to toggle using the inspection_pairs mapping for the pressed button
2. Apply the toggle operation to the current track set
3. Classify the station relationship (direct/indirect/disconnected) based on the pre-press map state

## Retrieved Lessons
- **Track Toggle Logic**: Pressing a button adds/removes the track between its assigned pair (K3 toggles BE)
- **Connectivity Classification**: 
  - Direct: Track exists between the pair
  - Indirect: No direct track but connected via other routes
  - Disconnected: No path exists
- **Pre-Press Analysis**: Classification depends solely on the map state before the toggle

## Execution Checklist
1. **Identify Target Track**: For K3, the target track is BE (from inspection_pairs)
2. **Check Current State**: BE is present in the initial tracks ["AB", "AC", "AE", "BC", "BD", "BE", "CD", "CE", "DE"]
3. **Classify Relationship**: 
   - BE track exists directly (direct classification)
   - No need for BFS/DFS as direct connection is confirmed
4. **Predict Post-Press State**: 
   - K3 press would remove BE track
   - Final tracks would be ["AB", "AC", "AE", "BC", "BD", "CD", "CE", "DE"]

## Cautions
- Assumes consistent toggle behavior for the same button/relationship pair
- Requires accurate initial track state observation
- Direct connection takes precedence over indirect paths for classification

Current observations and environment feedback always override this skill.