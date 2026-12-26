# Predict Track Edit After Button Press

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
State prediction for track map modifications after a button press based on inspection pair connectivity

## Possible Strategies
1. Classify the relationship of the inspection pair (direct/indirect/disconnected)
2. Apply rule-based edit based on the relationship state and button identity
3. Modify the track map accordingly and predict the resulting configuration

## Retrieved Lessons
- From `button-action-relationship-toggle`: Button actions modify tracks based on inspection pair connectivity state (direct/indirect/disconnected)
- From `state-prediction-r05-h05`: K3 adds BE when BE is disconnected, removes BE when BE is direct
- From `state-prediction-r05-h19`: K3 adds the inspection pair track when disconnected, removes it when direct

## Execution Checklist
1. Determine the inspection pair for the button (K3 → BE)
2. Check current track state (initially empty)
3. Classify relationship: BE is disconnected (no tracks present)
4. Apply rule: For K3 when BE is disconnected, add the BE track
5. Predict final track configuration: [BE]

## Cautions
- Rule consistency may vary between different trajectories
- Some rules show conflicting behavior (e.g., adding CE vs BE for K3 when disconnected)
- Direct relationship rules (removal) are less well-validated than disconnected rules
- Indirect relationship behavior remains unresolved in most skills

Current observations and environment feedback always override this skill.