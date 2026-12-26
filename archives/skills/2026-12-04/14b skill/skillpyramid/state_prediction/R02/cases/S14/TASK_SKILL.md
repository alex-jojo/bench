# Predict Track Toggle After Button Press

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
State prediction for track maps after single button presses, focusing on inspection pair toggling and relationship classification

## Possible Strategies
1. Identify the button's assigned pair using inspection_pairs mapping
2. Check if the pair's track exists in the current state
3. Toggle the track's presence (add if absent, remove if present)
4. Classify the relationship between the pair before toggle
5. Generate the updated track list with all other tracks unchanged

## Retrieved Lessons
- From state-prediction-r02-h03: Button presses toggle the track between their assigned pair (K1:AB, K2:CD, K3:BE)
- From state-prediction-r02-h12: Must verify current track presence before toggling as same button may have different effects in different states
- From state-prediction-r02-h17: Relationship classification is direct if track exists between pair, indirect if connected through other stations, disconnected if no route exists

## Execution Checklist
1. Confirm inspection pair for K3 is BE
2. Check if BE track exists in current tracks (AB, AC, AE, BC, BD, BE, CD)
3. Toggle BE track (remove since present)
4. Classify BE relationship before toggle as "direct" due to existing track
5. Generate updated track list: AB, AC, AE, BC, BD, CD

## Cautions
- Same button may have different effects in different states (verify current track presence)
- Relationship classification depends on pre-toggle state only
- Only the assigned pair's track is toggled; all other tracks remain unchanged

Current observations and environment feedback always override this skill.