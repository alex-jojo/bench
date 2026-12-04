# Predict Track Toggle for BE Pair

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
State prediction for track configuration changes after pressing K3 button in a station network with no initial tracks

## Possible Strategies
Apply inspection pair rules for button presses: 
1. Determine initial BE relationship state
2. Apply K3 button press effect based on relationship state
3. Classify resulting connection type

## Retrieved Lessons
- Toggle-inspection-pair-track: Toggle track presence between inspection pair stations based on relationship state
- State-prediction-r05-h07: Apply button press effects to inspection pair tracks with edge case handling (specifically for K3 when disconnected)

## Execution Checklist
1. Verify initial state: No tracks present (given in initial observation)
2. Classify BE relationship: Disconnected (no route exists between B and E)
3. Apply K3 button press effect for disconnected state:
   - Add connecting track via intermediate station (per state-prediction-r05-h01 example)
   - Specifically add CE track to connect B→C→E (per state-prediction-r05-h07 edge case)
4. Confirm final track configuration contains CE

## Cautions
- Initial state may affect toggle direction (add vs remove)
- Requires explicit verification of pre-state conditions
- Edge case handling for K3 when disconnected may add CE instead of BE

Current observations and environment feedback always override this skill.