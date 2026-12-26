# Button Press Track Prediction

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict the complete track map after pressing a button (K1, K2, or K3) based on the pre-press relationship (direct/indirect/disconnected) of the inspection pair assigned to that button.

## Possible Strategies
1. **Classify the pre-press relationship** of the inspection pair (direct/indirect/disconnected) using the current track map.
2. **Apply rule-based edits** based on the relationship state and button:
   - **Disconnected**: Add the direct track between the inspection pair.
   - **Connected (direct or indirect)**: Modify the network by removing a track connected to one of the inspection pair's stations or adding an unrelated track to alter connectivity patterns.

## Retrieved Lessons
- **button-action-based-on-inspection-pair-relationship**: When the inspection pair is disconnected, add the direct track. When connected, modify the network through indirect paths or unrelated tracks.
- **state-prediction-r09-h10**: For K3 (BE), when the relationship is direct, remove a track connected to B or E (e.g., BC). When disconnected, add an indirect connection (e.g., BD).
- **state-prediction-r09-h14**: For K3 (BE), when disconnected, add BE. When direct, remove a track connected to B or E (e.g., BC).
- **state-prediction-r09-h05**: For K3 (BE), when indirect, remove a track connected to A (e.g., AD).

## Execution Checklist
1. **Classify the pre-press relationship** of the inspection pair (BE):
   - **Direct**: Track BE exists.
   - **Indirect**: B and E are connected via other stations (e.g., B-A-E).
   - **Disconnected**: No path exists between B and E.
   
2. **Apply the rule for K3 (BE)**:
   - If **disconnected**: Add BE.
   - If **direct**: Remove a track connected to B or E (e.g., BC, AE, DE).
   - If **indirect**: Remove a track connected to B or E (e.g., BC, AE, DE) or add an unrelated track (e.g., BD).

3. **Modify the track map** accordingly and output the final configuration.

## Cautions
- The exact track to modify (add/remove) when the relationship is **connected** (direct/indirect) may vary, and no single rule guarantees a specific target.
- Some variations in behavior may exist, as observed in different trajectories (e.g., removing BC vs. AD for K3 when indirect).
- Always validate the final track configuration against the rule-based logic and the pre-press relationship classification.

Current observations and environment feedback always override this skill.