# Track Edit Prediction for K3 (BE Pair)

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict the complete track map after pressing K3 (BE inspection pair) based on the pre-press relationship classification (direct/indirect/disconnected)

## Possible Strategies
1. Classify BE relationship in initial state (direct/indirect/disconnected)
2. Apply K3-specific edit rule based on relationship classification
3. Modify track map accordingly and return final configuration

## Retrieved Lessons
- From state-prediction-r02-h13: K3 adds BE when BE is disconnected, but no explicit rule for direct connections
- From state-prediction-r02-h15: K3 removes a track connected to E (e.g., AE) when BE is direct
- From state-prediction-r02-h18: Relationship evaluation must precede button press, with shared logic for track edits

## Execution Checklist
1. Verify current track map contains BE (direct connection exists)
2. Determine relationship is "direct" based on BE track presence
3. Apply K3 rule for direct relationship: remove a track connected to E
4. Select AE as the target track for removal (based on observed patterns in retrieved skills)
5. Update track map by removing AE while preserving all other tracks

## Cautions
- Assumes consistent button-relationship mapping across states
- Relies on observed patterns rather than explicit rule tables
- May fail if relationship classification is incorrect
- Track removal target (AE) is inferred from patterns, not explicitly defined rules

Current observations and environment feedback always override this skill.