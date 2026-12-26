# Button Press Track Modification

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict the complete track map after a single button press (K1, K2, or K3) by evaluating the pre-press relationship (direct/indirect/disconnected) of the inspection pair assigned to that button and applying a rule-based edit.

## Possible Strategies
1. Evaluate the pre-press relationship between the inspection pair's stations (direct/indirect/disconnected)
2. Apply rule[action][relationship] to modify the track map:
   - If the inspection pair is **direct**, remove a track connected to one of the pair's stations (e.g., K3 removes BC when BE is direct)
   - If the inspection pair is **indirect** or **disconnected**, add a track that connects the pair indirectly (e.g., K2 adds BD when CD is disconnected)

## Retrieved Lessons
- **button-action-based-on-inspection-pair-relationship**: Button presses modify tracks based on the pre-press relationship of the inspection pair. Direct relationships trigger removal of the inspection pair's track or a connected track, while indirect/disconnected relationships trigger additions to create connectivity.
- **state-prediction-r09-h10**: Confirmed that K3 removes a track connected to the inspection pair (BE) when the pair is direct (e.g., BC removed in Step 6).
- **state-prediction-r09-h14**: Confirmed that K3 removes a track connected to B or E when BE is direct (e.g., BC removed in Step 7).

## Execution Checklist
1. **Classify the inspection pair's relationship** (direct/indirect/disconnected) based on the current track map:
   - **BE** is **direct** because the track BE exists in the current map.
2. **Apply the rule for K3 and direct relationship**:
   - Remove a track connected to B or E. Based on retrieved examples, BC is the target track.
3. **Update the track map** by removing BC while keeping all other tracks unchanged.

## Cautions
- The exact track to remove when the inspection pair is direct may vary depending on the current map state, but retrieved examples consistently show removal of a connected track (e.g., BC for K3).
- If no specific rule is available for a particular action-relationship combination, default to removing the inspection pair's track or a connected track.

Current observations and environment feedback always override this skill.