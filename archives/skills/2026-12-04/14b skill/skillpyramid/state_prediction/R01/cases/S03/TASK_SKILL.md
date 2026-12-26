# Predict Track Toggle After K1 Press

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict the complete track map after pressing K1, which toggles the direct track between stations A and B.

## Possible Strategies
Toggle the direct track between A and B based on its presence/absence in the initial state. Maintain all other tracks unchanged.

## Retrieved Lessons
- The `toggle-inspection-pair-track` skill confirms that pressing a button toggles the direct track between its assigned pair (add if absent, remove if present).
- State prediction skills emphasize verifying that only the inspection pair's direct track is modified, with no side effects on other tracks.

## Execution Checklist
1. Confirm the initial track map: AC, AD, AE, BC, BD, CD, DE
2. Identify the K1 inspection pair: AB
3. Check if AB exists in the initial map (it does not)
4. Add AB to the track map (since it's absent)
5. Ensure all other tracks remain unchanged

## Cautions
- Only the AB track should be modified; no other tracks should be added or removed.
- Verify that AB is treated as an undirected track (AB = BA).
- Confirm the initial state parsing is accurate to avoid incorrect toggling.

Current observations and environment feedback always override this skill.