# Track Modification Prediction for K2 Button Press

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict the complete track map after pressing K2 (inspection pair CD) by analyzing pre-press relationship and applying rule-based edits

## Possible Strategies
1. Classify CD relationship as indirect (C-B-D path exists)
2. Apply K2 rule for indirect CD: remove AC track
3. Preserve all other tracks unchanged

## Retrieved Lessons
- From state-prediction-r06-h03: When CD is indirectly connected (via A), remove AC track
- From state-prediction-r06-h13: K2 removes AC when CD is indirectly connected through A
- From state-prediction-r06-h19: K2 removes tracks connected to inspection pair stations when indirectly connected

## Execution Checklist
1. Verify current tracks: AB, AC, BC, BD, CE, DE
2. Determine CD relationship:
   - No direct CD track
   - Path C-B-D exists (indirect connection)
3. Apply K2 rule for indirect CD: remove AC track
4. Final tracks: AB, BC, BD, CE, DE

## Cautions
- Assumes consistent rule for K2 when CD is indirectly connected (remove AC)
- Does not account for alternative paths or different map states
- Relationship classification requires path verification

Current observations and environment feedback always override this skill.