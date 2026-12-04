# Predict Track Toggle After Button Press

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
State prediction for track map changes after a button press (K1/K2/K3) based on inspection pair relationships

## Possible Strategies
1. Identify inspection pair from button action (K1=AB, K2=CD, K3=BE)
2. Classify pre-press relationship state (direct/indirect/disconnected)
3. Apply toggle logic: remove track if direct, add track if indirect/disconnected

## Retrieved Lessons
- Button press effects follow consistent toggle logic: remove existing track for direct relationships, add track for indirect/disconnected states (state-prediction-r05-h01)
- Inspection pair mapping is fixed: K1 always affects AB, K2 affects CD, K3 affects BE (toggle-inspection-pair-track)
- Only the inspection pair's track is modified, other tracks remain unchanged (state-prediction-r05-h06)

## Execution Checklist
1. Confirm inspection pair for K1 is AB
2. Check current tracks for AB: present in initial state ([AB, AC, AD, AE, BD])
3. Classify AB relationship as direct (track exists)
4. Apply toggle: remove AB track
5. Maintain all other tracks (AC, AD, AE, BD)

## Cautions
- Same button may have different effects based on initial state (direct vs. indirect)
- Ensure only the inspection pair's track is modified
- No other tracks should be affected by the button press

Current observations and environment feedback always override this skill.