# Track Toggle Prediction for K2 (CD)

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict the complete track map after pressing K2 (CD) by applying relationship-based toggle rules to the inspection pair.

## Possible Strategies
1. Identify inspection pair CD from K2 action
2. Classify pre-press relationship as "direct" (CD track exists)
3. Apply rule: Remove direct track between inspection pair
4. Preserve all other tracks unchanged

## Retrieved Lessons
- state-prediction-r01-h19: Toggle pattern for CD relationship state shows direct relationships trigger track removal
- state-prediction-r01-h01: K2 action on direct CD relationship removes the CD track (evidenced in H01 trajectory)
- state-prediction-r01-h11: Button effects are strictly relationship-based with direct relationships triggering removal

## Execution Checklist
1. Confirm inspection pair is CD (from K2 action)
2. Verify CD track exists in current map (direct relationship)
3. Apply rule: Remove CD track
4. Ensure no other tracks are modified

## Cautions
- Only the inspection pair's direct track is modified
- Relationship classification must be accurate (direct/indirect/disconnected)
- No auxiliary track modifications occur for direct relationships

Current observations and environment feedback always override this skill.