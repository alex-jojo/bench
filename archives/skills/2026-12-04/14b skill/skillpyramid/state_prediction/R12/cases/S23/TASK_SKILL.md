# Predict Track Toggle After Press

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict the track map after pressing a button (K1, K2, or K3) by toggling the assigned pair's track based on its pre-press relationship state.

## Possible Strategies
1. Classify the relationship of the inspection pair (direct/indirect/disconnected) from the initial track map.
2. Apply toggle logic: if the pair has a direct track, remove it; if not, add it.
3. Maintain all other tracks unchanged.

## Retrieved Lessons
- From **state-prediction-r12-h03**: K1 toggles AB track (add/remove) based on its presence, with no effect on other tracks.
- From **state-prediction-r12-h02**: K1 consistently removes AB if present (observed in trajectory H02).
- From **state-prediction-r12-h13**: K1's behavior is to toggle AB directly, not other tracks.

## Execution Checklist
1. **Classify Relationship**:
   - Check if the inspection pair (AB for K1) has a direct track.
   - In this case, AB is present → relationship is *direct*.

2. **Apply Toggle**:
   - Remove AB from the track list (since it is present).

3. **Maintain Other Tracks**:
   - All tracks except AB remain unchanged.

## Cautions
- Relationship classification depends solely on the pre-press track map.
- Same button may have different effects in different states (e.g., K1 removes AB if present, adds if absent).
- Ensure no unintended track modifications occur; only the inspection pair's track is toggled.

Current observations and environment feedback always override this skill.