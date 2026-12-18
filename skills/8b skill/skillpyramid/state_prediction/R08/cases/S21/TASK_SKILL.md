# Button Track Toggle and Relationship Classification

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Classifies the pre-press relationship between inspection pair stations and toggles the corresponding track based on its presence.

## Possible Strategies
1. Verify current track existence for inspection pair AB (K1)
2. Classify pre-press relationship using track presence and connectivity
3. Apply toggle operation to AB track
4. Predict resulting track map state

## Retrieved Lessons
- Inspection pair AB is directly connected by track AB (present in initial state)
- Button K1 toggles the track associated with its inspection pair
- Only the inspection pair's track is modified; all other tracks remain unchanged

## Execution Checklist
- Confirm AB track exists in current map (it does)
- Classify pre-press relationship as DIRECT (direct track exists)
- Apply toggle operation to AB track (remove it)
- Update track map to exclude AB while preserving all other tracks (AC, AD, AE, BD, BE, CE, DE)

## Cautions
- Toggling AB will break direct connectivity between A and B
- Other pairs like BE (connected via BE track) remain unaffected
- Ensure no unintended edits to non-inspection-pair tracks
- Verify final map excludes AB while maintaining all other tracks

Current observations and environment feedback always override this skill.