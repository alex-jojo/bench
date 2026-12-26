# Track Prediction for K3 Button Press

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
State prediction for railway track configuration after pressing K3 button with empty initial state

## Possible Strategies
1. Classify pre-press relationship of BE pair
2. Apply rule table operation for K3 button and identified relationship
3. Execute track edit operation
4. Output resulting track configuration

## Retrieved Lessons
- From state-prediction-r11-h05: When BE is disconnected, K3 toggles tracks connected to E (e.g., adds AE if absent)
- From state-prediction-r11-h19: K3 adds AE when BE is disconnected (observed in trajectory H19)
- From state-prediction-r11-h07: Rule table confirms K3 adds AE when BE is disconnected

## Execution Checklist
1. Confirm initial tracks are empty (as per observation)
2. Classify BE relationship as disconnected (no tracks present)
3. Identify rule: K3 with disconnected BE adds AE
4. Apply edit: Add AE track to empty map

## Cautions
- Rule table operations may vary by state; verify initial relationship classification first
- Multiple skills suggest adding AE rather than BE directly when BE is disconnected
- Ensure no other tracks are present that might affect the edit target

Current observations and environment feedback always override this skill.