# Track Toggle Prediction for K1

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
State prediction for track map after pressing K1 (AB inspection pair) based on pre-press connectivity status

## Possible Strategies
1. Determine initial relationship between A and B
2. Apply toggle logic: remove track if direct, add track if indirect/disconnected
3. Preserve all non-AB tracks unchanged

## Retrieved Lessons
- Button press toggles inspection pair track based on pre-press relationship (button-press-track-toggle-based-on-relationship)
- K1 consistently toggles AB track when tested (state-prediction-r09-h15)
- Initial track analysis must confirm direct/indirect/disconnected status (state-prediction-r09-h12)

## Execution Checklist
1. Verify initial track configuration contains AB (direct connection)
2. Confirm no other paths between A and B (no need for indirect check)
3. Remove AB track from the map
4. Maintain all other tracks (AC, AD, AE, BC, BD, BE, CD) unchanged

## Cautions
- Only AB track should be modified
- Must not alter tracks unrelated to inspection pair
- Ensure accurate initial relationship classification
- Conflicting cases (like BD addition in some trajectories) require further validation but not applicable here

Current observations and environment feedback always override this skill.