# Track Modification Prediction for K2 Button Press

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict the complete track map after pressing K2 (CD inspection pair) based on pre-press relationship between C and D

## Possible Strategies
1. Determine pre-press relationship between C and D (direct/indirect/disconnected)
2. Apply rule-based edit for K2 button and identified relationship
3. Compute resulting track configuration by modifying current tracks

## Retrieved Lessons
- From state-prediction-r06-h03: K2 removes AC when C-D are indirectly connected (via A)
- From state-prediction-r06-h13: K2 removes tracks connected to C or D when relationship is indirect
- From state-prediction-r06-h19: K2 removes AC when CD is indirectly connected

## Execution Checklist
1. **Check C-D connectivity**:
   - Direct: CD track exists
   - Indirect: Path exists through other stations (e.g., C-E-D)
   - Disconnected: No path between C and D

2. **Apply K2 rule**:
   - If indirect (as in current state): Remove AC track
   - If disconnected: Add DE track (as observed in H03 step 5)
   - If direct: Rule not explicitly defined in retrieved skills

3. **Update track map**:
   - Remove AC from current tracks [AB, AC, AE, BD, CE, DE]
   - Final tracks: AB, AE, BD, CE, DE

## Cautions
- Rules for K2 when CD is direct are not explicitly defined in retrieved skills
- Track removal depends on current map state (AC is target here but could vary)
- Always verify connectivity before/after changes

Current observations and environment feedback always override this skill.