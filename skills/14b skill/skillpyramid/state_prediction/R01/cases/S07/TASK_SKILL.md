# Predict Track Toggle After Button Press

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict the complete track map after a single button press that toggles the direct track between its assigned inspection pair.

## Possible Strategies
1. Identify the inspection pair for the pressed button (K3 → BE)
2. Check if the direct track between the pair exists in the current map
3. Toggle the track's presence (add if absent, remove if present)
4. Maintain all other tracks unchanged
5. Classify the relationship between the pair before the press

## Retrieved Lessons
- The `toggle-inspection-pair-track` skill confirms that button presses toggle the direct track between their assigned pair (add if absent, remove if present)
- Inconsistent cases where buttons affect unrelated tracks (e.g., K3 removing DE) are considered data errors or untested edge cases
- Classification before the press requires checking connectivity (direct, indirect, or disconnected)

## Execution Checklist
1. Verify the button's inspection pair (K3 → BE)
2. Check if BE exists in the current track list (initial tracks: AC, AD, AE, BD, CE, DE → BE is absent)
3. Add BE to the track list (since it's absent)
4. Maintain all other tracks unchanged
5. Classify the BE relationship before the press:
   - B is connected to D (BD)
   - D is connected to E (DE)
   - Therefore, B-E are indirectly connected

## Cautions
- Same button may have different effects based on initial state (though this skill assumes consistent toggle behavior for the inspection pair)
- Unresolved cases where buttons affect unrelated tracks are outside this skill's scope
- Always verify connectivity classification before/after toggle

Current observations and environment feedback always override this skill.