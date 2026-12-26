# Track Prediction for K3 Button Press

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict the complete track map after pressing K3 (BE inspection pair) by toggling the BE track based on its pre-press relationship state.

## Possible Strategies
1. Classify BE relationship state (direct/indirect/disconnected) from initial tracks
2. Apply rule-based edit (remove BE if direct, add BE if disconnected/indirect)
3. Preserve all other tracks unchanged

## Retrieved Lessons
- From state-prediction-r05-h05: K3 removes BE when directly connected (observed in step H05-1)
- From state-prediction-r05-h19: K3 removes BE when direct (confirmed in step H19-3)
- From state-prediction-r05-h12: K3 adds BE when disconnected (observed in step H12-5)

## Execution Checklist
1. Verify initial tracks contain BE (direct connection)
2. Apply rule: remove BE track when inspection pair is directly connected
3. Maintain all other tracks (AB, AE, BC, BD, CD, CE, DE)
4. Confirm no other tracks are modified

## Cautions
- Requires accurate relationship classification (direct/indirect/disconnected)
- Assumes consistent rule application for K3 (remove BE when direct)
- Depends on correct identification of inspection pair BE

Current observations and environment feedback always override this skill.