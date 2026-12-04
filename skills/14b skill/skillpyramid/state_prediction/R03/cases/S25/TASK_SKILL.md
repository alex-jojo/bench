# Track Prediction After K3 Press

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict the presence/absence of all tracks after pressing K3 (which inspects BE pair) based on the initial connectivity state between B and E.

## Possible Strategies
1. Classify initial BE relationship (direct/indirect/disconnected)
2. Apply state-dependent toggle based on relationship classification
3. Output final track configuration with only modified track

## Retrieved Lessons
- From button-toggle-state-dependent-track: Toggle track based on pre-press relationship
- From state-prediction-r03-h03: Button press effects depend on station relationship state
- From state-prediction-r03-h07: K3 removes BE when present (direct), adds when absent (disconnected)
- From state-prediction-r03-h19: K3 toggles BE track based on pre-press relationship

## Execution Checklist
1. Verify initial tracks are empty (as per initial observation)
2. Classify BE relationship as disconnected (no tracks present)
3. Apply toggle: Add BE track (since disconnected)
4. Confirm no other tracks are modified (only BE is toggled)

## Cautions
- Initial state classification must be accurate (empty map = disconnected)
- Same button may have different effects in different initial states
- Only BE track is modified; all other tracks remain unchanged

Current observations and environment feedback always override this skill.