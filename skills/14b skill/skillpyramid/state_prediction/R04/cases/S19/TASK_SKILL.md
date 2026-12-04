# Track Toggle Inspection Pair

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict the complete track map after a single button press (K1, K2, or K3) by toggling the track between the assigned inspection pair (AB, CD, or BE) based on their pre-press relationship.

## Possible Strategies
1. Evaluate the pre-press relationship between the inspection pair stations (direct, indirect, or disconnected)
2. Toggle the track between the inspection pair:
   - Add the track if the pair is disconnected or indirectly connected
   - Remove the track if the pair is directly connected
3. Keep all other tracks unchanged

## Retrieved Lessons
- From `track-toggle-inspection-pair`: The toggle logic depends on the pre-press relationship classification (direct/indirect/disconnected). If indirect or disconnected, add the track; if direct, remove it.
- From `state-prediction-r04-h07`: K2 toggles the CD track, but anomalies like BD being removed in some cases remain unexplained.
- From `state-prediction-r04-h03`: Some trajectories include secondary modifications (e.g., removing BD when CD is disconnected), but these are not universally applicable.

## Execution Checklist
1. Identify the inspection pair for the button press (K2 → CD)
2. Analyze current track connectivity for the inspection pair (C and D):
   - Direct: CD track exists
   - Indirect: C and D are connected via other stations
   - Disconnected: No route exists between C and D
3. Based on the relationship:
   - If indirect or disconnected: Add CD track
   - If direct: Remove CD track
4. Update the track map with the change, keeping all other tracks unchanged

## Cautions
- Relationship classification depends on full connectivity, not just direct tracks
- Same button may have different effects in different states (e.g., K2 might remove BD in some cases)
- Do not assume secondary modifications unless explicitly documented for the current trajectory

Current observations and environment feedback always override this skill.