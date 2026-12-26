# Track Toggle Prediction

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
State prediction for track maps after single button presses, based on inspection pair relationships (direct/indirect/disconnected)

## Possible Strategies
1. Classify inspection pair's pre-press relationship (direct/indirect/disconnected)
2. Toggle track presence for inspection pair based on classification:
   - Direct → Remove track
   - Indirect/Disconnected → Add track
3. Maintain all other tracks unchanged

## Retrieved Lessons
- From "button-press-track-toggle-based-on-relationship": Buttons toggle tracks between assigned pairs based on pre-press connectivity status
- From "state-prediction-r09-h15": K1 consistently toggles AB track when tested
- From "state-prediction-r09-h12": Buttons may have side effects, but primary effect is on inspection pair

## Execution Checklist
1. Confirm current tracks: AB, AC, AD, AE, BC, BD, CD
2. Classify AB relationship:
   - Direct (track exists between A and B)
3. Apply toggle rule for K1 (AB pair):
   - Remove AB track (since relationship is direct)
4. Maintain all other tracks unchanged

## Cautions
- Same button may have different effects in different states
- Verify pre-press configuration before applying toggle
- Unresolved cases may involve side effects on non-inspection pair tracks

Current observations and environment feedback always override this skill.