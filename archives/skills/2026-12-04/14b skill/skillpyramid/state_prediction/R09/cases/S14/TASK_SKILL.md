# Track Toggle Prediction

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
State prediction for track maps after single button presses based on inspection pair connectivity status

## Possible Strategies
Determine pre-press relationship of inspection pair (direct, indirect, disconnected), apply toggle (add/remove) based on relationship type, preserve all other tracks

## Retrieved Lessons
- button-press-track-toggle-based-on-relationship: Toggling logic based on pre-press connectivity status
- state-prediction-r09-h10: Button press effects based on inspection pair relationship
- state-prediction-r09-h08: Button press effects analysis for inspection pairs

## Execution Checklist
1. Analyze initial track configuration: Current tracks are AB, AC, AE, BC, BD, BE, CD
2. Classify inspection pair (BE) relationship: Direct (BE track exists)
3. Apply toggle operation: Remove BE track
4. Generate final track list: AB, AC, AE, BC, BD, CD

## Cautions
Same button may have different effects in different initial states; must verify pre-press relationship before applying toggle. Some trajectories show side effects (e.g., BD added with K2), but these are untested and not part of the core toggle logic for K3.

Current observations and environment feedback always override this skill.