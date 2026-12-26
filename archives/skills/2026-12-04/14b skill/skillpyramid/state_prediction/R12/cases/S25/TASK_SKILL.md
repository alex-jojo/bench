# Predict Track Toggle for K3 (BE Pair)

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict the track map after pressing K3 (BE pair) when the initial state has no tracks, focusing on the direct/indirect/disconnected classification of BE.

## Possible Strategies
1. Classify initial BE relationship as disconnected (no tracks present)
2. Apply K3 button's toggle effect on BE track (add if absent, remove if present)
3. Predict final track configuration and connectivity classification

## Retrieved Lessons
- From state-prediction-r12-h02: K3 button press adds a track, but the specific track depends on context. However, the problem states that same button and relationship should select same edit.
- From state-prediction-r12-h03: K3 adds BD track in specific trajectory, but this may not apply when initial state is disconnected.
- From state-prediction-r12-h12: K3 button press should affect its assigned pair (BE), not other tracks.

## Execution Checklist
1. Confirm initial track state is empty (no tracks present)
2. Classify BE relationship as disconnected (no direct or indirect path)
3. Apply K3 button press: Add BE track (since it's absent)
4. Verify final track map contains BE track
5. Classify BE relationship as direct (direct track exists)

## Cautions
- Initial state determines toggle direction (add vs remove). In this case, BE is absent so it will be added.
- Same button may have different effects in different states, but problem states consistency for same button and relationship.
- Focus on BE pair specifically, not other tracks like CD or AD as in some retrieved skills.

Current observations and environment feedback always override this skill.