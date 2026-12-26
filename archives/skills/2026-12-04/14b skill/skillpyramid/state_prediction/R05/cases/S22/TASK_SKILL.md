# Predict Track Toggle After Press

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
State prediction for track maps after button presses that toggle inspection pair tracks

## Possible Strategies
1. Identify inspection pair from button press (K3 → BE)
2. Check if pair has direct track (BE is present in current tracks)
3. Apply toggle operation: remove direct track, add for indirect/disconnected
4. Maintain all other tracks unchanged

## Retrieved Lessons
- Button press effects depend on initial relationship state (state-prediction-r05-h01)
- Toggle track presence based on relationship state (toggle-inspection-pair-track)
- Shared toggle logic with edge case handling for inspection pairs (state-prediction-r05-h07)

## Execution Checklist
1. Confirm inspection pair for K3 is BE
2. Check if BE track exists in current map (yes)
3. Apply direct relationship rule: remove BE track
4. Verify no other tracks are modified
5. Confirm all other tracks (AB, AE, BC, BD, CE, DE) remain unchanged

## Cautions
- Same button may have different effects based on initial state
- Must verify relationship classification before applying toggle
- Edge cases may involve adding intermediate tracks for disconnected pairs

Current observations and environment feedback always override this skill.