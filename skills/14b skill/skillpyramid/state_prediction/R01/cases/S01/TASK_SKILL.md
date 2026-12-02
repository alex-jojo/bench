# Predict Track Toggle After Press

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
State prediction for track maps after a button press that toggles the direct track between its assigned inspection pair.

## Possible Strategies
1. Identify the button's assigned inspection pair using the inspection_pairs mapping
2. Check if the direct track between the pair exists in the current state
3. Toggle the track's presence (add if absent, remove if present)
4. Maintain all other tracks unchanged

## Retrieved Lessons
- The toggle-inspection-pair-track skill establishes the core mechanism of adding/removing the direct track between a button's assigned pair
- State-prediction-r01-h10 confirms this approach for inspection pair state prediction
- State-prediction-r01-h18 emphasizes maintaining other tracks unchanged while toggling the target pair

## Execution Checklist
1. Verify the button press action (K2 in this case)
2. Confirm the inspection pair for K2 is CD
3. Check if CD exists in the current track list
4. Remove CD from the track list (since it's present)
5. Ensure no other tracks are modified
6. Return the updated track list with CD removed

## Cautions
- Same button may have different effects in different states (though this skill assumes standard toggle behavior)
- Ensure only the target pair's direct track is toggled
- Do not modify any tracks outside the inspection pair

Current observations and environment feedback always override this skill.