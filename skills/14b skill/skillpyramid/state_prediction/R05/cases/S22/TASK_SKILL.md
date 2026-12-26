# Track Prediction for K3 Button Press

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict the complete track map after pressing K3 (BE inspection pair) based on pre-press relationship classification and rule-based editing

## Possible Strategies
1. Classify BE relationship as direct (track exists), indirect (connected via other stations), or disconnected
2. Apply rule-based edit: remove BE if direct, add BE if disconnected/indirect
3. Maintain all other tracks unchanged

## Retrieved Lessons
- From state-prediction-r05-h05: K3 removes BE when directly connected (observed in step H05-3)
- From state-prediction-r05-h19: K3 removes BE when direct (confirmed in step H19-3)
- From state-prediction-r05-h12: Direct relationship triggers removal (step H12-6)

## Execution Checklist
1. Confirm current tracks: AB, AE, BC, BD, BE, CE, DE
2. Classify BE relationship: Direct (BE track exists)
3. Apply rule: Remove BE track (K3 action for direct relationship)
4. Maintain all other tracks: AB, AE, BC, BD, CE, DE

## Cautions
- Ensure accurate relationship classification (direct vs indirect)
- Verify rule consistency across different trajectories
- Confirm no other tracks are affected by the button press

Current observations and environment feedback always override this skill.