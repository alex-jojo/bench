# Track Edit Predictor for K3 (BE)

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict the complete track map after pressing K3 (BE) based on the pre-press relationship classification between B and E.

## Possible Strategies
1. Classify the pre-press relationship between B and E (direct/indirect/disconnected)
2. Apply K3's rule for that relationship state (from state-prediction-r02-h13/h15)
3. Modify the track map by adding/removing the specified track

## Retrieved Lessons
- From state-prediction-r02-h13: When BE is direct, K3 removes a track connected to E (e.g., AE)
- From track-edit-based-on-relationship: Relationship classification requires graph traversal to check for direct tracks or alternative paths

## Execution Checklist
1. Check if BE is already present in the track list (direct connection)
2. If direct: Remove a track connected to E (AE in observed examples)
3. If indirect: Add a track connecting E to another station (DE in observed examples)
4. If disconnected: Add the direct BE track

## Cautions
- The specific track to remove/add depends on observed patterns (e.g., AE for direct BE)
- Relationship classification requires checking for alternative paths (indirect connection)
- Always verify the pre-press state before applying edits

Current observations and environment feedback always override this skill.