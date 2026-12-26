# Track Modification Prediction for K1 Press

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict the complete track map after pressing K1 (AB inspection pair) based on pre-press relationship classification and rule-based edits

## Possible Strategies
1. Classify AB relationship as direct (track exists)
2. Apply K1 rule for direct AB relationship: remove AE track
3. Generate final map by removing AE from current tracks

## Retrieved Lessons
- From state-prediction-r06-h16: K1 removes AE when AB is direct
- From state-prediction-r06-h03: K1 removes AE when AB is direct
- From state-prediction-r06-h13: K1 removes AE when AB is direct

## Execution Checklist
1. Verify current tracks contain AB (direct relationship)
2. Confirm K1 action targets AE track for removal when AB is direct
3. Generate new track list by removing AE from [AB, AC, AD, AE, BC, BD, CD]

## Cautions
- Only applies when AB is direct (track exists)
- Assumes consistent rule: K1 removes AE when AB is direct
- Does not modify tracks unrelated to AB inspection pair

Current observations and environment feedback always override this skill.