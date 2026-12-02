# Predict Track Toggle After Press

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict the track map configuration after a button press by toggling the direct track between the button's assigned inspection pair, and classify the relationship between the pair before the toggle.

## Possible Strategies
1. Identify the button's assigned inspection pair (K1: AB, K2: CD, K3: BE)
2. Check if the direct track between the pair exists in the current map
3. Toggle the track's presence (add if absent, remove if present)
4. Classify the relationship between the pair before the toggle as direct, indirect, or disconnected

## Retrieved Lessons
- The `toggle-inspection-pair-track` skill confirms that pressing a button toggles the direct track between its assigned pair (add if absent, remove if present)
- State prediction skills (e.g., state-prediction-r01-h18) validate that the toggle operation affects only the direct track between the inspection pair
- Conflicts in some trajectories suggest the same button may have different effects depending on the initial state, but the toggle logic remains consistent for the assigned pair

## Execution Checklist
1. Identify the button's assigned inspection pair (K2 → CD)
2. Check if the direct track (CD) exists in the current track list
3. Toggle the track's presence:
   - If present (as in the initial observation), remove it
   - If absent, add it
4. Classify the relationship between the inspection pair before the toggle:
   - Direct: Track exists between the pair (CD is present)
   - Indirect: No direct track but connected through other stations
   - Disconnected: No route connects the stations

## Cautions
- The same button may have different effects in different initial states, but the toggle logic applies only to the direct track between the inspection pair
- Ensure no other tracks are modified beyond the inspection pair's direct connection
- Conflicts in some trajectories suggest potential data inconsistencies, but the toggle logic remains the core mechanism

Current observations and environment feedback always override this skill.