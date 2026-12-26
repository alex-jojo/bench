# Track Toggle Predictor

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict the complete track map after a single button press by applying relationship-state-dependent toggle rules to the inspection pair.

## Possible Strategies
1. Identify inspection pair from action (K2 → CD)
2. Classify pre-press relationship (direct/indirect/disconnected)
3. Apply toggle rule: remove track if direct, add track if disconnected
4. Preserve all other tracks unchanged

## Retrieved Lessons
- From state-prediction-r01-h19: K2/CD follows a toggle pattern where direct connections are removed
- From track-toggle-based-on-relationship: Direct relationships trigger track removal, disconnected relationships trigger track addition

## Execution Checklist
1. Confirm inspection pair for K2 is CD
2. Check current tracks for CD connection (present in initial observation)
3. Classify relationship as "direct" (track CD exists)
4. Apply rule: Remove CD track (per toggle logic for direct relationships)
5. Maintain all other tracks: AB, AC, AD, BD, BE, CE

## Cautions
- Same action may have different effects in different states (verify pre-press relationship first)
- Only the inspection pair's direct track is modified; all other tracks remain unchanged
- Do not assume auxiliary track modifications unless indirect-path-modification is explicitly required

Current observations and environment feedback always override this skill.