# Button Press Track Prediction

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict the complete track map after a single button press (K1, K2, or K3) based on the pre-press relationship (direct/indirect/disconnected) of the assigned inspection pair.

## Possible Strategies
1. Classify the pre-press relationship of the inspection pair using connectivity analysis
2. Apply rule-based modifications based on relationship state:
   - Direct → Remove the inspection pair's track
   - Indirect/Disconnected → Add a track that creates indirect connectivity
3. Maintain all other tracks unchanged

## Retrieved Lessons
- From `state-prediction-r09-h10`: Buttons remove direct inspection pair tracks and add indirect connections when disconnected
- From `track-modification-based-on-inspection-relationship`: Direct relationships trigger removal of the inspection pair's track
- From `state-prediction-r09-h05`: K1 removes AB when direct (confirmed in multiple trajectories)

## Execution Checklist
1. Evaluate pre-press relationship of inspection pair (AB for K1):
   - Direct: AB track exists
   - Indirect: AB track absent but connected via other stations
   - Disconnected: No path between A and B
2. For K1 with AB pair:
   - If direct: Remove AB track
   - If indirect/disconnected: Add a track connecting A and B via another station (e.g., AD, AE, AC, etc.)
3. Maintain all other tracks unchanged

## Cautions
- Rule consistency varies across buttons (K1, K2, K3) and states
- Some trajectories show exceptions (e.g., K3 modifying unrelated tracks)
- Always verify against explicit rule tables if available

Current observations and environment feedback always override this skill.