# Track Toggle Classification

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Classify the relationship between stations in an inspection pair (direct, indirect, disconnected) before a button press, based on the current track map and toggle rules.

## Possible Strategies
1. Verify current track existence for inspection pair AB
2. Evaluate direct connection presence
3. Confirm alternative routing possibilities

## Retrieved Lessons
- track-toggle-classification: Confirms direct connection existence despite potential alternative routes. The classification is based solely on the pre-press state, not the post-press outcome. Only the track for the inspection pair is toggled; other tracks remain unchanged.

## Execution Checklist
- Check if AB track exists in current tracks: Yes (AB is present)
- Determine connection type: Direct (track exists)
- Confirm no other tracks need to be considered for classification

## Cautions
- Assumes button press will toggle exactly one track (AB)
- Requires complete track list visibility (current tracks: AB, AC, AD, AE, BC, BD, BE, CE, DE)
- Ignores potential state changes from other buttons

Current observations and environment feedback always override this skill.