# Predict Track Edit for K2 Button Press

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict the track map modifications after pressing K2 (CD inspection pair) based on the pre-press relationship between C and D.

## Possible Strategies
1. Analyze current track configuration for CD connectivity
2. Classify CD relationship state (direct/indirect/disconnected)
3. Apply K2 edit rule: remove CD if direct, add CD if indirect/disconnected
4. Generate updated track map with CD track modified accordingly

## Retrieved Lessons
- From `state-prediction-r12-h12`: K2 uses CD toggle logic that removes CD when directly present and adds CD when absent/indirect
- From `toggle-cd-track`: CD track modification depends solely on pre-press C-D relationship status
- From `state-prediction-r12-h02`: Inspection pair relationship analysis determines the edit operation

## Execution Checklist
1. Check current track list for direct CD connection
   - Current tracks: AC, AE, BC, BD, BE, CE, DE
   - No CD track present
2. Determine C-D relationship:
   - C connected to A, B, E
   - D connected to B, E
   - Path C-B-D and C-E-D exist
   - Relationship is INDIRECT
3. Apply K2 rule for indirect relationship:
   - Add CD track
4. Maintain all other tracks unchanged

## Cautions
- Relationship classification depends on exact track configuration
- Same action may have different effects in different states
- Only CD track is modified; all other tracks remain as-is

Current observations and environment feedback always override this skill.