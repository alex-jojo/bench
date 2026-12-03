# Track Toggle Classification

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Classify the relationship (direct, indirect, disconnected) between stations in an inspection pair before a button press, based on the current track map and toggle rules.

## Possible Strategies
1. Confirm the inspection pair (AB for K1) and check if the track exists in the current map.
2. If the track exists, classify as "direct".
3. If absent, check for indirect paths via other tracks.
4. If no indirect path exists, classify as "disconnected".

## Retrieved Lessons
- Use track toggling rules to assess pre-press connectivity states.
- Only the track for the inspection pair is toggled; other tracks remain unchanged.
- Indirect paths are determined by the presence of other tracks in the map.

## Execution Checklist
- **Input**: Current tracks [AB, AC, AD, AE, BD, BE, CE, DE], inspection pair AB, button K1.
- **Check**: Track AB exists in the current map.
- **Classification**: "direct" (track exists between A and B).
- **Post-Press Note**: Pressing K1 will remove AB, but classification occurs pre-press.

## Cautions
- Analysis must occur pre-press; toggle effects only apply post-press.
- Ensure no indirect paths are mistakenly considered when the direct track exists.
Current observations and environment feedback always override this skill.