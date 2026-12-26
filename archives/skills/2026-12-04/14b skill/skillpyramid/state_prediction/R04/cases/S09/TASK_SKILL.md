# Track Toggle Inspection Pair

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict the complete track map after pressing a button (K1, K2, or K3) assigned to a station pair (AB, CD, or BE), considering the pre-press relationship between the stations.

## Possible Strategies
1. Classify the pre-press relationship between the inspection pair stations (direct, indirect, disconnected)
2. Toggle the track between the inspection pair based on the relationship:
   - Direct: Remove the track
   - Indirect/Disconnected: Add the track
3. Maintain all other tracks unchanged

## Retrieved Lessons
- From `track-toggle-inspection-pair`: Toggle the track between the inspection pair based on pre-press relationship (direct → remove, indirect/disconnected → add)
- From `state-prediction-r04-h07`: Buttons always toggle the track between the assigned inspection pair stations (K1 → AB, K2 → CD, K3 → BE)
- From `state-prediction-r04-h06`: Button effects depend on pre-press relationship, but core toggle logic applies to the inspection pair track

## Execution Checklist
1. Evaluate the pre-press relationship between the inspection pair stations (BE for K3):
   - Check if a direct track exists (BE)
   - Check if a path exists through other stations (indirect)
   - If no path exists (disconnected)
2. Toggle the track between the inspection pair:
   - If direct (BE exists), remove BE
   - If indirect/disconnected (BE does not exist), add BE
3. Confirm all other tracks remain unchanged

## Cautions
- Same button may have different effects in different initial states
- Requires accurate pre-press relationship classification
- Does not handle secondary track modifications beyond the inspection pair
- Some trajectories show exceptions (e.g., adding AC/DE instead of BE), but these are not part of the core toggle logic

Current observations and environment feedback always override this skill.