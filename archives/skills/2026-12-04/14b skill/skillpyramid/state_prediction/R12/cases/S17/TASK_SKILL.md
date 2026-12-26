# Track Toggle Prediction for K1

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict the track map state after pressing K1, considering the initial relationship classification of the AB pair and applying consistent toggle logic.

## Possible Strategies
1. Classify the initial AB relationship as "direct" due to existing AB track
2. Apply toggle logic for K1: remove AB track when present (as per state-prediction-r12-h02 observations)
3. Maintain all other tracks unchanged

## Retrieved Lessons
- From state-prediction-r12-h03: K1 actions modify tracks based on inspection pair relationship state
- From state-prediction-r12-h02: K1 removes AB track when present (observed in trajectory H02)
- From state-prediction-r12-h13: K1 may have inconsistent behavior but relationship-based toggling is reliable

## Execution Checklist
1. Confirm initial tracks include AB (direct connection)
2. Apply K1 toggle: remove AB track (since it's present)
3. Ensure no other tracks are modified
4. Verify final map contains all original tracks except AB

## Cautions
- K1 behavior depends on pre-press relationship classification
- Same button may have different effects in different states (as noted in state-prediction-r12-h15)
- Always verify relationship classification before applying toggle logic

Current observations and environment feedback always override this skill.