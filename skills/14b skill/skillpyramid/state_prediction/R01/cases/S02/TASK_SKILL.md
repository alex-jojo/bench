# Predict Track Toggle After Press

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
State prediction for track maps after a single button press, focusing on toggling the direct track between the button's assigned inspection pair.

## Possible Strategies
1. Identify the button's assigned inspection pair using the inspection_pairs mapping
2. Check if the direct track between the pair exists in the initial state
3. Toggle the track's presence (remove if present, add if absent)
4. Maintain all other tracks unchanged

## Retrieved Lessons
- The toggle-inspection-pair-track skill confirms that button presses toggle direct tracks between assigned pairs (add if absent, remove if present)
- State-prediction-r01-h10 validates using this toggle logic for inspection pair state prediction
- State-prediction-r01-h18 demonstrates proper track state management for CD pairs

## Execution Checklist
1. Confirm the button's assigned inspection pair (K2 → CD)
2. Check initial presence of CD track in the map
3. Toggle CD track: remove if present, add if absent
4. Ensure no other tracks are modified
5. Classify the pre-press relationship for CD:
   - Direct: CD track exists (initial state)
   - Indirect: CD track absent but connected via other stations
   - Disconnected: No connection between C and D

## Cautions
- Button effects depend on initial state; same action may have different outcomes based on current track configuration
- Always verify that only the inspection pair's direct track is toggled
- Do not assume other tracks change unless explicitly stated in the problem

Current observations and environment feedback always override this skill.