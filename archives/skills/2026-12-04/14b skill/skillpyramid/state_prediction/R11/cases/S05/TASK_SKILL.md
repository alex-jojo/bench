# Track Toggle State Prediction

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict the complete track map after a button press affecting a specific inspection pair, and classify the relationship between the pair before the press.

## Possible Strategies
1. Identify the inspection pair from the action (K1=AB, K2=CD, K3=BE)
2. Check if the inspection pair's track exists in the current map
3. Toggle the track's presence (add if absent, remove if present)
4. Classify the relationship between the pair before the press (direct/indirect/disconnected)
5. Output the updated track map with the toggled track

## Retrieved Lessons
- The track-toggle-inspection-pair skill provides the core mechanism for toggling tracks between assigned pairs (L0)
- State-prediction-r11-h15 shows that K3 (BE) can affect other tracks in some cases, but the primary toggle mechanism should be applied to the assigned pair (L1)
- State-prediction-r11-h14 notes potential anomalies with K1 and K3 but confirms the shared toggle logic for K2 (CD) (L1)

## Execution Checklist
1. Confirm the inspection pair for the action (K3=BE)
2. Check current track map for BE:
   - If present: remove BE
   - If absent: add BE
3. Leave all other tracks unchanged
4. Classify the BE relationship before the press:
   - Direct: BE exists in the current map
   - Indirect: BE doesn't exist but stations are connected through other tracks
   - Disconnected: No route connects B and E

## Cautions
- The toggle logic applies only to the inspection pair's track (BE in this case)
- Indirect connections through other stations should be considered for classification but not modified
- Anomalies observed in some cases (e.g., K3 affecting other tracks) should be noted but not assumed in standard execution

Current observations and environment feedback always override this skill.