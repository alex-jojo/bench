# Predict Track Toggle After Button Press

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
State prediction for track maps after toggling inspection pair tracks (state_prediction class)

## Possible Strategies
1. Identify the button's assigned station pair (K1=AB, K2=CD, K3=BE)
2. Check if the pair's track exists in the initial state
3. Toggle the track's presence (remove if present, add if absent)
4. Classify the pair's relationship before the toggle (direct/indirect/disconnected)

## Retrieved Lessons
- From state-prediction-r02-h03: Buttons toggle only their assigned pair's track (K1=AB, K2=CD, K3=BE)
- From state-prediction-r02-h18: Initial track verification is critical before applying toggle logic
- From state-prediction-r02-h04: Confirmed K1 toggles AB track presence in multiple observations

## Execution Checklist
1. Verify initial tracks: AB, AC, AD, AE, BD
2. Confirm K1's assigned pair: AB
3. Check AB's presence in initial state (present)
4. Apply toggle: Remove AB from track list
5. Maintain all other tracks: AC, AD, AE, BD
6. Classify AB relationship before toggle: Direct (track exists)

## Cautions
- Ensure toggle operation only affects the specific pair (AB)
- Maintain all other tracks unchanged
- Verify classification before toggle (direct in this case)
- Some trajectories show anomalies (e.g., K2 affecting BC instead of CD), but this skill follows consistent toggle rules for K1=AB

Current observations and environment feedback always override this skill.