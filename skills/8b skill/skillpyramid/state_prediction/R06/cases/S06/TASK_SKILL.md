# Track Map Prediction for K2 (CD)

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict the track map after pressing K2 by analyzing the pre-press relationship of inspection pair CD and applying the button's edit to determine the post-press configuration.

## Possible Strategies
1. Verify CD track presence in current state (absent)
2. Assess connectivity between C and D using existing tracks (AC, AE, CE, DE, BD)
3. Apply K2's edit (add CD track)
4. Confirm all other tracks remain unchanged

## Retrieved Lessons
- **state-prediction-r06-h04**: CD is disconnected in initial state but connected via AC/AE/DE indirect path
- **button-press-relationship-check**: K2 toggles CD track (add if absent, remove if present)
- **state-prediction-r06-h20**: Button press modifies only inspection pair track

## Execution Checklist
- Confirm CD track is absent from initial state (✓)
- Verify indirect connectivity via AC-AE-DE path (✓)
- Apply K2 edit to add CD track (✓)
- Maintain all other tracks (AB, AC, AE, BD, CE, DE) unchanged (✓)

## Cautions
- Ensure indirect routes are properly accounted for in connectivity checks
- Verify button edit only modifies CD track
- No contradictions detected in this state

Current observations and environment feedback always override this skill.