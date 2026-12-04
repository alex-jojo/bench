# Track State Prediction for K3 Button Press

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict the track map configuration after pressing K3 (BE inspection pair) based on the current state and toggle logic.

## Possible Strategies
1. Identify the inspection pair for K3 (BE)
2. Check if BE track exists in the current map
3. Toggle BE track (remove if present, add if absent)
4. Maintain all other tracks unchanged

## Retrieved Lessons
- From state-prediction-r12-h03: K3 action modifies BD track when BE relationship is indirect/disconnected, but this appears to be an exception
- From state-prediction-r12-h07: K3 removes BD when BE relationship is indirect, adds BD when disconnected, but these patterns are inconsistent with direct relationship handling
- From state-prediction-r12-h02: K3 behavior is inconsistent with inspection pair, but the problem constraints require consistent button-relationship mapping

## Execution Checklist
1. Confirm current track map contains BE (direct connection)
2. Execute K3 press which should remove BE track (as it's direct)
3. Ensure no other tracks are modified (AB, AE, BC, BD, CE, DE remain)
4. Verify final track map excludes BE

## Cautions
- Some retrieved skills suggest K3 might modify unrelated tracks (BD), but this contradicts the problem's constraint that same button/relationship always selects same edit
- Must prioritize problem constraints over inconsistent skill observations
- Verify that only BE track is toggled based on its direct connection status

Current observations and environment feedback always override this skill.