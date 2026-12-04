# Track Toggle Prediction for K1 Button Press

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict the track map configuration after pressing K1 (AB inspection pair) and classify the AB relationship state before the press.

## Possible Strategies
1. Check if AB track exists in current state
2. Toggle AB track (add if absent, remove if present)
3. Classify AB relationship as direct if track exists

## Retrieved Lessons
- From state-prediction-r12-h02: K1 toggles AB track (removes if present)
- From state-prediction-r12-h03: K1 action affects AB pair directly
- From state-prediction-r12-h13: K1 may have inconsistent behavior but AB is primary target

## Execution Checklist
1. Confirm current tracks include AB (present)
2. Execute K1 press to remove AB track
3. Verify no other track modifications occur
4. Classify AB relationship as "direct" before toggle

## Cautions
- Ensure only AB track is modified
- Verify classification occurs before any toggle
- Confirm no unintended track changes (AE/AD) as seen in some trajectories

Current observations and environment feedback always override this skill.