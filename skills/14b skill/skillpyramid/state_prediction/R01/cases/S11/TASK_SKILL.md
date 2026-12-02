# Predict Track Toggle Effect

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict the complete track map after pressing a button that toggles the direct track between its assigned inspection pair, and classify the pair's connectivity state before the toggle.

## Possible Strategies
1. Identify the button's assigned inspection pair from the inspection_pairs mapping
2. Check if the direct track between the pair exists in the current state
3. Toggle the track's presence (add if absent, remove if present)
4. Classify the pair's connectivity state before the toggle (direct/indirect/disconnected)

## Retrieved Lessons
- The toggle-inspection-pair-track skill provides the core mechanism for toggling direct tracks between assigned pairs
- State prediction skills (e.g., H18, H08) demonstrate handling of track state changes with similar parameters
- Button presses consistently toggle the direct track between their assigned pair, but may have state-dependent side effects in some cases

## Execution Checklist
1. Identify the button's assigned pair (K1=AB, K2=CD, K3=BE)
2. Check if the direct track between the pair exists in the current map
3. Toggle the track (add if absent, remove if present)
4. For pre-press classification:
   - If direct track exists: classify as "direct"
   - If no direct track but connected via other stations: classify as "indirect"
   - If no connection exists: classify as "disconnected"

## Cautions
- Ensure correct identification of the button's assigned pair from the inspection_pairs mapping
- Verify that track toggling only affects the specific pair, not other connections
- Accurately assess pre-press connectivity state considering indirect paths
- Some button presses may have state-dependent side effects beyond simple track toggling (as observed in H02 and H17)

Current observations and environment feedback always override this skill.